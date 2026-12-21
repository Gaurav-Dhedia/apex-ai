import requests
from bs4 import BeautifulSoup
from ddgs import DDGS


class WebService:
    """Provides live web search and web page summarization support."""

    def search_web(self, query: str, max_results: int = 5) -> list[dict[str, str]]:
        """
        Searches the web using DuckDuckGo and returns a list of results:
        [{'title': ..., 'href': ..., 'body': ...}]
        """
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=max_results))
            return [
                {
                    "title": r.get("title", "Untitled Source"),
                    "href": r.get("href", ""),
                    "body": r.get("body", ""),
                }
                for r in results
                if r.get("href")
            ]
        except Exception:
            return []

    def fetch_page_text(self, url: str, max_chars: int = 6000) -> str | None:
        """
        Downloads a web page and extracts readable paragraph text for summarization.
        """
        try:
            headers = {"User-Agent": "Mozilla/5.0 (APEX AI Research Module)"}
            resp = requests.get(url, headers=headers, timeout=10)
            resp.raise_for_status()

            soup = BeautifulSoup(resp.text, "html.parser")
            # Remove scripts, styles, and navigation clutter
            for tag in soup(["script", "style", "noscript", "header", "footer", "nav"]):
                tag.decompose()

            text = " ".join(soup.get_text(separator=" ").split())
            return text[:max_chars] if text else None
        except Exception:
            return None

    def format_results_for_prompt(self, results: list[dict[str, str]]) -> str:
        """Formats search results cleanly for Gemini context injection."""
        if not results:
            return ""
        blocks = []
        for idx, item in enumerate(results, start=1):
            blocks.append(
                f"[{idx}] {item['title']}\nURL: {item['href']}\nSnippet: {item['body']}"
            )
        return "\n\n".join(blocks)
