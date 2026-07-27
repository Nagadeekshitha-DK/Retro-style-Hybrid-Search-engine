import sys
import os
import requests
from bs4 import BeautifulSoup

# Add project root folder
sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

# Database functions
from database.database_connection import (
    insert_document,
    update_document,
    check_url_exists
)

# Text processing
from text_processor import (
    clean_text,
    word_frequency
)

# Link extractor
from link_extractor import extract_internal_links

# Queue Manager
from queue_manager import QueueManager


# ---------------------------------------------
# Configuration
# ---------------------------------------------
MAX_PAGES = 100

REQUEST_TIMEOUT = 10


# ---------------------------------------------
# Crawl Single Page
# ---------------------------------------------
def crawl_page(url, queue):

    print("\n========================================")
    print("Crawling :", url)

    try:

        response = requests.get(
            url,
            timeout=REQUEST_TIMEOUT
        )

        print("Status Code :", response.status_code)

        if response.status_code != 200:

            print("Failed to Crawl Website")

            queue.mark_visited(url)

            return

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # --------------------------
        # Extract Title
        # --------------------------
        if soup.title:

            title = soup.title.text.strip()

        else:

            title = "No Title"

        # --------------------------
        # Extract Content
        # --------------------------
        raw_content = soup.get_text(
            separator=" ",
            strip=True
        )

        content = clean_text(raw_content)

        # --------------------------
        # Word Frequency
        # --------------------------
        frequency = word_frequency(content)

        print("\nTop 10 Words")

        for word, count in frequency.most_common(10):

            print(f"{word} : {count}")

        # --------------------------
        # Database
        # --------------------------
        if check_url_exists(url):

            update_document(
                url,
                title,
                content,
                "Updated"
            )

            print("\nWebsite Re-indexed Successfully!")

        else:

            insert_document(
                url,
                title,
                content,
                "Indexed"
            )

            print("\nWebsite Indexed Successfully!")

        # --------------------------
        # Mark as Visited
        # --------------------------
        queue.mark_visited(url)

        # --------------------------
        # Extract Internal Links
        # --------------------------
        links = extract_internal_links(
            url,
            response.text
        )

        print("\nInternal Links Found :", len(links))

        # --------------------------
        # Add Links to Queue
        # --------------------------
        for link in links:

            queue.add_url(link)

    except Exception as e:

        print("ERROR :", e)

        queue.mark_visited(url)

    print("========================================")
    # ---------------------------------------------
# Seed URLs
# ---------------------------------------------
seed_urls = [

    "https://www.python.org",

    "https://www.djangoproject.com",

    "https://flask.palletsprojects.com"

]


# ---------------------------------------------
# Initialize Queue
# ---------------------------------------------
queue = QueueManager(
    max_pages=MAX_PAGES
)

# Add seed URLs to queue
for url in seed_urls:

    queue.add_url(url)


# ---------------------------------------------
# Start Crawling
# ---------------------------------------------
print("\n========================================")
print("RETRO SEARCH ENGINE CRAWLER")
print("========================================")

while queue.can_continue():

    current_url = queue.get_next_url()

    if current_url is None:

        break

    crawl_page(
        current_url,
        queue
    )

    # Show current crawler status
    queue.show_status()


# ---------------------------------------------
# Crawling Completed
# ---------------------------------------------
print("\n========================================")
print("CRAWLING COMPLETED")
print("========================================")

print("Pages Crawled :", queue.visited_count())

print("Queue Remaining :", queue.queue_size())

print("========================================")