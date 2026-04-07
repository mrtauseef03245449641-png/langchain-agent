"""Search tool for local agent using DuckDuckGo."""

from ddgs import DDGS


def search_web(query: str) -> str:
    """
    Search the web using DuckDuckGo.

    Args:
        query: The search query string.

    Returns:
        A string containing the search results with titles and snippets.
    """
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