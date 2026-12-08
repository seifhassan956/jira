
"""Async Jira MCP client."""

import time
from contextlib import asynccontextmanager

from langchain.mcp import MCPAdapter

from qa_automation.integrations.jira.jiraauth import get_jira_client


class JiraClient:
    """Async Jira MCP client."""

    def __init__(self, client=None):
        self.client = client or get_jira_client()
        self.tools = []
        self.connected = False

    def _reset(self):
        self.connected = False
        self.tools = []

    @asynccontextmanager
    async def connect(self):
        """Connect to the Jira MCP server and discover its tools."""
        start_time = time.perf_counter()

        try:
            async with self.client as client:
                async with MCPAdapter(client) as adapter:
                    self.tools = await adapter.list_tools()
                    self.connected = True

                    try:
                        yield self

                    finally:
                        self._reset()

        except Exception:
            self._reset()
            raise

    def get_tools(self):
        """Return discovered Jira tools."""
        if not self.connected:
            raise RuntimeError(
                "JiraClient is not connected. Use 'async with jira.connect()'."
            )

        return self.tools
