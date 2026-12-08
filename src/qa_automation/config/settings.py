import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    jira_url = os.getenv("JIRA_URL")
    jira_email = os.getenv("JIRA_EMAIL")
    jira_token = os.getenv("JIRA_TK")
    jira_cloud_id = os.getenv("JIRA_CLOUD_ID")

    jira_mcp_url = os.getenv("JIRA_MCP_URL")
    jira_mcp_token=os.getenv('JIRA_MCP_TOKEN')
    jira_api_tk=os.getenv('JIRA_API_TK')
    jira_cloud_id = os.getenv("JIRA_CLOUD_ID")
    jira_account_id = os.getenv("JIRA_ACCOUNT_ID")

    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")   
    CF_ACCOUNT_ID = os.getenv('CF_ACCOUNT_ID')
    CF_AI_API_KEY = os.getenv('CF_AI_API_KEY')  
    OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL")
    DASHSCOPE_API_KEY= os.getenv("DASHSCOPE_API_KEY")
    DASHSCOPE_BASE_URL= os.getenv("DASHSCOPE_BASE_URL")
    OPENROUTER_API_KEY= os.getenv("OPENROUTER_API_KEY")
    HUGGINGFACES_API_KEY = os.getenv("HF_TOKEN")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")  

    AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
    AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
    AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o")


settings = Settings()
