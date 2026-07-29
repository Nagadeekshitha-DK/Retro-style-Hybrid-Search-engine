import os

from serpapi import GoogleSearch
from dotenv import load_dotenv

# -----------------------------------------
# Load Environment Variables
# -----------------------------------------
load_dotenv()

API_KEY = os.getenv("SERPAPI_KEY")


# -----------------------------------------
# Web Search using SerpAPI
# -----------------------------------------
def web_search(query):

    print("\n========================================")
    print("WEB SEARCH")
    print("========================================")
    print("Query :", query)
    print("API Key Loaded :", "YES" if API_KEY else "NO")

    try:

        params = {
            "engine": "google",
            "q": query,
            "api_key": API_KEY,
            "num": 5
        }

        search = GoogleSearch(params)

        results = search.get_dict()

        print("\nRaw API Response Keys :")
        print(results.keys())

        if "error" in results:

            print("\nSerpAPI Error :")
            print(results["error"])

            return []

        web_results = []

        if "organic_results" in results:

            print("\nOrganic Results Found :",
                  len(results["organic_results"]))

            for item in results["organic_results"]:

                web_results.append({

                    "title": item.get("title", ""),

                    "link": item.get("link", ""),

                    "snippet": item.get("snippet", "")

                })

        else:

            print("\nNo organic_results returned by SerpAPI")

        print("\nTotal Web Results :", len(web_results))
        print("========================================\n")

        return web_results

    except Exception as e:

        print("\n========================================")
        print("WEB SEARCH ERROR")
        print(e)
        print("========================================\n")

        return []