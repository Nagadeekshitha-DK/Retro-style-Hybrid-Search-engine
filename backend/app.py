from flask import (
    Flask,
    render_template,
    request
)

import sys
import os

# -----------------------------------------
# Add project root folder
# -----------------------------------------
sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

# -----------------------------------------
# Local Search
# -----------------------------------------
from backend.search import search_document

# -----------------------------------------
# Web Search
# -----------------------------------------
from backend.web_search import web_search


# -----------------------------------------
# Project Root
# -----------------------------------------
BASE_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)


# -----------------------------------------
# Configure Flask
# -----------------------------------------
app = Flask(
    __name__,
    template_folder=os.path.join(
        BASE_DIR,
        "templates"
    ),
    static_folder=os.path.join(
        BASE_DIR,
        "static"
    )
)


# -----------------------------------------
# Home Page
# -----------------------------------------
@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# -----------------------------------------
# Search Page
# -----------------------------------------
@app.route("/search", methods=["POST"])
def search():

    keyword = request.form["keyword"].strip()

    print("\n========================================")
    print("USER SEARCH :", keyword)
    print("========================================")

    # -------------------------------------
    # Local Search
    # -------------------------------------
    local_results, search_time = search_document(
        keyword
    )

    # Strong local results
    strong_local = len(local_results) > 0

    print("Local Results :", len(local_results))
    print("Strong Local :", strong_local)

    # -------------------------------------
    # Web Search
    # -------------------------------------
    web_results = web_search(
        keyword
    )

    print("Web Results :", len(web_results))
    print("========================================\n")

    # -------------------------------------
    # Send Data to HTML
    # -------------------------------------
    return render_template(
        "index.html",
        keyword=keyword,
        results=local_results,
        web_results=web_results,
        strong_local=strong_local,
        search_time=search_time,
        result_count=len(local_results),
        web_count=len(web_results)
    )


# -----------------------------------------
# Run Flask
# -----------------------------------------
if __name__ == "__main__":

    app.run(
        debug=True
    )