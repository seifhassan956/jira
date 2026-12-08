
"""Jira agent factory with LLM, middleware, and lifecycle logging."""

import time
from contextlib import asynccontextmanager
from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.agents.middleware import ModelCallLimitMiddleware
from langgraph.checkpoint.memory import InMemorySaver

from llm_factory.Shared_llm import LLMFactory
from qa_automation.Agents.jira.jira_skills import load_skill
from qa_automation.integrations.jira.jiraclient import JiraClient
from qa_automation.middleware.Jira.jira_middleware import (
    ArgFixMiddleware,
    DeleteApprovalMiddleware,
    DiscoverParseMiddleware,
    ToolOutputCapMiddleware,
)
from qa_automation.prompts.jira.jira_prompt import JIRA_SYSTEM_PROMPT


MAX_LOOPS = LLMFactory.MAX_LOOPS
CHECKPOINTER = InMemorySaver()

# Only these tools are bound to the model. Every bound tool's schema is sent on EVERY model call
# (~80% of the input tokens before this allowlist), and this agent has no use for the Confluence,
# Loom, Graph or people tools the MCP server also exposes. All other Jira operations remain
# reachable through discover + executeRead / executeWrite / executeDestructive.
JIRA_ALLOWED_TOOLS = {
    "discover",
    "executeRead",
    "executeWrite",
    "executeDestructive",
    "createJiraIssue",
    "editJiraIssue",
    "getJiraIssue",
    "searchJiraIssuesUsingJql",
    "transitionJiraIssue",
    "addOrEditJiraIssueComment",
}


def select_tools(all_tools: list) -> list:
    """Keep only the allowlisted tools; fall back to all tools if the server renamed them."""
    kept = [t for t in all_tools if t.name in JIRA_ALLOWED_TOOLS]
    missing = JIRA_ALLOWED_TOOLS - {t.name for t in kept}

    if not kept:
        return all_tools

    return kept


@asynccontextmanager
async def build_jira_agent():
    """
    Build and yield the Jira agent.

    Manages:
        - LLM initialization
        - Jira MCP connection
        - Tool discovery
        - Middleware registration
        - Agent creation
        - Agent lifecycle logging
    """

    llm = LLMFactory().get_llm()

    jira = JiraClient()

    async with jira.connect():
        all_tools = jira.get_tools()
        tools = select_tools(all_tools) + [load_skill]

        middleware = [
            DiscoverParseMiddleware(),
            ArgFixMiddleware(),
            DeleteApprovalMiddleware(),
            ToolOutputCapMiddleware(),
            ModelCallLimitMiddleware(
                run_limit=MAX_LOOPS,
                exit_behavior="end",
            ),
        ]

        agent = create_agent(
            model=llm,
            tools=tools,
            system_prompt=JIRA_SYSTEM_PROMPT,
            middleware=middleware,
            checkpointer=CHECKPOINTER,
        )

        yield agent