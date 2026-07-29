import sys
import os
import time

# Add project root folder
sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from database.database_connection import connect_database


# ---------------------------------------------
# Search Documents
# ---------------------------------------------
def search_document(keyword):

    start_time = time.time()

    connection = connect_database()

    cursor = connection.cursor()

    keywords = keyword.lower().split()

    where_conditions = []
    score_parts = []
    values = []

    for word in keywords:

        like = "%" + word + "%"

        # -----------------------------
        # Search Conditions
        # -----------------------------
        where_conditions.append(
            """
            (
                LOWER(title) LIKE %s
                OR LOWER(url) LIKE %s
                OR LOWER(content) LIKE %s
            )
            """
        )

        values.extend([
            like,
            like,
            like
        ])

        # -----------------------------
        # Ranking
        # -----------------------------
        score_parts.append(
            """
            (
                CASE

                    WHEN LOWER(title)=LOWER(%s)
                    THEN 100

                    WHEN LOWER(title) LIKE %s
                    THEN 60

                    ELSE 0

                END

                +

                CASE

                    WHEN LOWER(url) LIKE %s
                    THEN 40

                    ELSE 0

                END

                +

                CASE

                    WHEN LOWER(content) LIKE %s
                    THEN 5

                    ELSE 0

                END
            )
            """
        )

        values.extend([
            word,
            like,
            like,
            like
        ])

    where_clause = " OR ".join(where_conditions)

    score_clause = " + ".join(score_parts)

    query = f"""
    SELECT *,
    ({score_clause}) AS score

    FROM documents

    WHERE {where_clause}

    HAVING score >= 40

    ORDER BY
        score DESC,
        title ASC
    """

    cursor.execute(
        query,
        tuple(values)
    )

    results = cursor.fetchall()

    print("\n==============================")
    print("SEARCH :", keyword)
    print("LOCAL RESULTS :", len(results))

    if results:

        for row in results[:10]:

            print("--------------------------------")
            print("Title :", row[2])
            print("URL   :", row[1])
            print("Score :", row[-1])

    else:

        print("No Strong Local Results")

    print("==============================\n")

    cursor.close()
    connection.close()

    end_time = time.time()

    search_time = round(
        end_time - start_time,
        4
    )

    return results, search_time