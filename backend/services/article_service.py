
import requests
import traceback

from bs4 import BeautifulSoup
from googlenewsdecoder import gnewsdecoder


def extract_article_content(url: str) -> str:
    """
    Decode Google News URL and extract article content.
    """

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
        )
    }

    try:
        print("Starting article extraction...")

        # Step 1: Decode Google News URL
        decoded = gnewsdecoder(url)

        print("Decoder response:", decoded)

        if decoded.get("success"):
            article_url = decoded.get("decoded_url", url)
        else:
            article_url = url

        print("Article URL:", article_url)

        # Step 2: Fetch original article
        response = requests.get(
            article_url,
            headers=headers,
            timeout=15
        )

        print("HTTP Status:", response.status_code)

        response.raise_for_status()

        # Step 3: Parse webpage
        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Remove unnecessary elements
        for element in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside"
        ]):
            element.decompose()

        # Step 4: Extract paragraphs
        paragraphs = soup.find_all("p")

        content = "\n".join(
            paragraph.get_text(" ", strip=True)
            for paragraph in paragraphs
            if paragraph.get_text(strip=True)
        )

        print("Extracted content length:", len(content))

        return content[:12000]

    except Exception:
        traceback.print_exc()
        return ""
