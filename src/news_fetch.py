import feedparser
from urllib.parse import quote


def fetch_articles(topic: str, max_per_feed: int = 4) -> list[dict]:
    """Pull top headlines for a topic from multiple outlets via Google News RSS."""
    sources = {
        "Reuters": f"https://news.google.com/rss/search?q={quote(topic)}+site:reuters.com&hl=en-US&gl=US&ceid=US:en",
        "BBC": f"https://news.google.com/rss/search?q={quote(topic)}+site:bbc.com&hl=en-US&gl=US&ceid=US:en",
        "AP News": f"https://news.google.com/rss/search?q={quote(topic)}+site:apnews.com&hl=en-US&gl=US&ceid=US:en",
        "Al Jazeera": f"https://news.google.com/rss/search?q={quote(topic)}+site:aljazeera.com&hl=en-US&gl=US&ceid=US:en",
    }

    results = []
    for outlet, url in sources.items():
        feed = feedparser.parse(url)
        entries = feed.entries[:max_per_feed]
        if not entries:
            continue
        entry = entries[0]  # top hit per outlet
        results.append(
            {
                "outlet": outlet,
                "title": entry.get("title", ""),
                "summary": entry.get("summary", ""),
                "link": entry.get("link", ""),
                "published": entry.get("published", ""),
            }
        )
    return results


"""
Note: summary from RSS is often short/snippet-only —
good enough for sentiment/framing, no scraping needed (keeps it free + fast).
"""
