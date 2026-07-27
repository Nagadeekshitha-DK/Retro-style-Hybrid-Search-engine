import os

from serpapi import GoogleSearch
from dotenv import load_dotenv

# Load .env file
load_dotenv()

API_KEY = os.getenv("SERPAPI_KEY")


def web_search(query):

    try:

        params = {
            "engine": "google",
            "q": query,
            "api_key": API_KEY,
            "num": 5
        }

        search = GoogleSearch(params)

        results = search.get_dict()

        web_results = []

        if "organic_results" in results:

            for item in results["organic_results"]:

                web_results.append({

                    "title": item.get("title", ""),

                    "link": item.get("link", ""),

                    "snippet": item.get("snippet", "")

                })

        return web_results

    except Exception as e:

        print("Web Search Error :", e)

        return []