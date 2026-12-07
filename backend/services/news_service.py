
import feedparser
from urllib.parse import quote


def fetch_news(topic: str, limit: int = 5) -> list[dict]:
    """
    Fetch recent news articles related to a research topic.
    """

    encoded_topic = quote(topic)

    url = (
        "https://news.google.com/rss/search?"
        f"q={encoded_topic}&hl=en-IN&gl=IN&ceid=IN:en"
    )

    feed = feedparser.parse(url)

    articles = []

    for entry in feed.entries[:limit]:
        articles.append({
            "title": entry.get("title", "No title"),
            "link": entry.get("link", ""),
            "published": entry.get("published", ""),
            "source": entry.get("source", {}).get(
                "title", "Unknown source"
            )
        })

    return articles
