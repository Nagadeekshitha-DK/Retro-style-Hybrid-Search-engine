from collections import deque


class QueueManager:

    def __init__(self, max_pages=50):

        # Maximum pages to crawl
        self.max_pages = max_pages

        # Queue of URLs waiting to be crawled
        self.queue = deque()

        # URLs already crawled
        self.visited = set()

    # -------------------------------
    # Add a new URL to the queue
    # -------------------------------
    def add_url(self, url):

        if (
            url not in self.visited
            and url not in self.queue
            and len(self.visited) < self.max_pages
        ):

            self.queue.append(url)

    # -------------------------------
    # Get next URL from the queue
    # -------------------------------
    def get_next_url(self):

        if len(self.queue) == 0:
            return None

        return self.queue.popleft()

    # -------------------------------
    # Mark URL as visited
    # -------------------------------
    def mark_visited(self, url):

        self.visited.add(url)

    # -------------------------------
    # Queue size
    # -------------------------------
    def queue_size(self):

        return len(self.queue)

    # -------------------------------
    # Number of visited pages
    # -------------------------------
    def visited_count(self):

        return len(self.visited)

    # -------------------------------
    # Can the crawler continue?
    # -------------------------------
    def can_continue(self):

        return (
            len(self.queue) > 0
            and len(self.visited) < self.max_pages
        )

    # -------------------------------
    # Display crawler status
    # -------------------------------
    def show_status(self):

        print("\n====================================")

        print("Pages Crawled :", self.visited_count())

        print("Queue Size    :", self.queue_size())

        print("Maximum Pages :", self.max_pages)

        print("====================================")