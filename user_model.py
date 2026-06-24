from config.db_config import get_db_connection

def create_table():
    conn = get_db_connection()

    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            available BOOLEAN NOT NULL
        )
    ''')

    existing = conn.execute("SELECT COUNT(*) as count FROM users").fetchone()

    if existing["count"] == 0:
        conn.execute("INSERT INTO users (name, available) VALUES ('John', 1)")
        conn.execute("INSERT INTO users (name, available) VALUES ('Sarah', 0)")

    conn.commit()
    conn.close()
