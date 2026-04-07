"""Search Agent using OpenAI Agent SDK."""

import os
from dotenv import load_dotenv
from agents import Agent, Runner, function_tool
from duckduckgo_search import DDGS

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY not set in environment or .env file")


@function_tool
def search_web(query: str) -> str:
    """Search the web using DuckDuckGo."""
    ddgs = DDGS()
    results = ddgs.text(query, max_results=5)

    if not results:
        return f"No results found for: {query}"

    output = f"Search results for '{query}':\n\n"
    for i, result in enumerate(results, 1):
        title = result.get("title", "No title")
        href = result.get("href", "")
        body = result.get("body", "No description")
        output += f"{i}. {title}\n"
        output += f"   {body}\n"
        output += f"   URL: {href}\n\n"

    return output


search_agent = Agent(
    name="Search Agent",
    instructions="""You are a helpful search assistant. Use the search_web tool to find
    current information when needed. Always provide accurate and relevant results.""",
    tools=[search_web],
    model="gpt-4o-mini",
)


def run_query(query: str) -> str:
    """Run a search query through the agent."""
    result = Runner.run_sync(search_agent, query)
    return result.final_output