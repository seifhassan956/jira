from pathlib import Path

from fastmcp import Client
from fastmcp.client.auth import OAuth
from key_value.aio.stores.disk import DiskStore

from qa_automation.config.settings import settings


PROJECT_ROOT = Path(__file__).resolve().parents[3]
TOKEN_DIR = PROJECT_ROOT / ".jira_oauth"


def get_jira_client() -> Client:
    TOKEN_DIR.mkdir(parents=True, exist_ok=True)
    return Client(
        settings.jira_mcp_url,
        auth=OAuth(
            mcp_url=settings.jira_mcp_url,
            client_name="Jira Agent",
            token_storage=DiskStore(directory=str(TOKEN_DIR)),
        ),

    )