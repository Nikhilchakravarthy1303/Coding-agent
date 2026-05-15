from duckduckgo_search import DDGS
import json

def search_web(query: str, max_results: int = 5) -> str:
    """
    Search the web using DuckDuckGo and return the results as a JSON string.
    """
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
            if not results:
                return "No results found."
            return json.dumps(results, indent=2)
    except Exception as e:
        return f"An error occurred while searching: {str(e)}"
