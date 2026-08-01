import mysql.connector


# Connect to MySQL
def connect_database():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="SearchEngine@123",
        database="retro_search_engine"
    )

    return connection


# Insert data into documents table
def insert_document(url, title, content, status):

    connection = connect_database()

    cursor = connection.cursor()

    query = """
    INSERT INTO documents (url, title, content, status)
    VALUES (%s, %s, %s, %s)
    """

    values = (url, title, content, status)

    cursor.execute(query, values)

    connection.commit()

    print("Data Inserted Successfully!")

    cursor.close()
    connection.close()


# Update existing document
def update_document(url, title, content, status):

    connection = connect_database()

    cursor = connection.cursor()

    query = """
    UPDATE documents
    SET
        title = %s,
        content = %s,
        status = %s
    WHERE url = %s
    """

    values = (
        title,
        content,
        status,
        url
    )

    cursor.execute(query, values)

    connection.commit()

    print("Data Updated Successfully!")

    cursor.close()
    connection.close()


# Retrieve all documents
def retrieve_documents():

    connection = connect_database()

    cursor = connection.cursor()

    query = "SELECT * FROM documents"

    cursor.execute(query)

    records = cursor.fetchall()

    for row in records:
        print(row)

    cursor.close()
    connection.close()


# retrieve_documents()



# Check whether URL already exists
def check_url_exists(url):

    connection = connect_database()

    cursor = connection.cursor(buffered=True)

    query = """
    SELECT url
    FROM documents
    WHERE url = %s
    """

    values = (url,)

    cursor.execute(query, values)

    result = cursor.fetchone()

    cursor.close()
    connection.close()

    return result