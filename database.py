import sqlite3

DB_PATH = "usersDB.db"

def init_db():
    # Create a connection to the database
    conn = sqlite3.connect(DB_PATH)

    # Create a cursor object to execute SQL statements
    cursor = conn.cursor()

    # Create a table called 'users'
    cursor.execute(""" CREATE TABLE IF NOT EXISTS users (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        email TEXT  UNIQUE NOT NULL,
                        password TEXT NOT NULL) 
                    """)

    conn.commit()
    conn.close()

def get_connection():
    conn = sqlite3.connect(DB_PATH)

    # Per ottenre i risultati in formato dizionario
    conn.row_factory = sqlite3.Row
    return conn


def dict_factory(cursor, row):
    """Convert DB items into dictionary objects.

    This function convert items from the db in the form of a dictionary instead than of a list.
    It ensure a proper jsonification of the items.
    Returns dictionary item
    """
    d = dict()
    for idx, col in enumerate(cursor.description):
        d[col[0]] = row[idx]
    return d

# Creo il db solo se viene eseguito direttamente
if __name__ == '__main__':
    init_db()
    print("Database created successfully.")
