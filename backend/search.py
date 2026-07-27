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

    keywords = keyword.strip().split()

    where_conditions = []
    ranking_parts = []
    values = []

    for word in keywords:

        search_word = "%" + word + "%"

        # WHERE condition
        where_conditions.append(
            "(title LIKE %s OR content LIKE %s)"
        )

        values.append(search_word)
        values.append(search_word)

        # Better Ranking
        ranking_parts.append(
            """
            (
                CASE
                    WHEN LOWER(title) LIKE LOWER(%s)
                    THEN 20
                    ELSE 0
                END
            )
            +
            (
                (
                    LENGTH(LOWER(content))
                    -
                    LENGTH(
                        REPLACE(
                            LOWER(content),
                            LOWER(%s),
                            ''
                        )
                    )
                )
                /
                LENGTH(%s)
            )
            """
        )

        values.append(search_word)
        values.append(word)
        values.append(word)

    where_clause = " OR ".join(where_conditions)

    ranking_query = " + ".join(ranking_parts)

    query = f"""
    SELECT *,
    ({ranking_query}) AS score

    FROM documents

    WHERE {where_clause}

    HAVING score >= 5

    ORDER BY score DESC
    """

    cursor.execute(query, tuple(values))

    results = cursor.fetchall()

    cursor.close()
    connection.close()

    end_time = time.time()

    search_time = round(
        end_time - start_time,
        4
    )

    return results, search_time