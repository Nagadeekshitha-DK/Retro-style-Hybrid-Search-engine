from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse


def extract_internal_links(base_url, html):

    """
    Extract all internal links from a webpage.

    Parameters:
        base_url (str): URL of the current page.
        html (str): HTML content.

    Returns:
        list: Unique internal URLs.
    """

    soup = BeautifulSoup(html, "html.parser")

    links = set()

    base_domain = urlparse(base_url).netloc

    for tag in soup.find_all("a", href=True):

        href = tag["href"].strip()

        # Ignore empty links
        if href == "":
            continue

        # Ignore page anchors
        if href.startswith("#"):
            continue

        # Ignore email links
        if href.startswith("mailto:"):
            continue

        # Ignore JavaScript links
        if href.startswith("javascript:"):
            continue

        # Convert relative URL to absolute URL
        absolute_url = urljoin(base_url, href)

        parsed = urlparse(absolute_url)

        # Only crawl HTTP/HTTPS
        if parsed.scheme not in ("http", "https"):
            continue

        # Only keep links from the same domain
        if parsed.netloc != base_domain:
            continue

        # Remove query parameters and fragments
        clean_url = (
            parsed.scheme
            + "://"
            + parsed.netloc
            + parsed.path.rstrip("/")
        )

        links.add(clean_url)

    return sorted(list(links))