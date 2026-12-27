
import sqlite3

def create_database():

    conn = sqlite3.connect("phishguard.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            result TEXT NOT NULL,
            scan_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_scan(url, result):

    conn = sqlite3.connect("phishguard.db")

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO scans (url, result) VALUES (?, ?)",
        (url, result)
    )

    conn.commit()
    conn.close()


def get_scans():

    conn = sqlite3.connect("phishguard.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM scans ORDER BY id DESC"
    )

    records = cursor.fetchall()

    conn.close()

    return records


if __name__ == "__main__":
    create_database()
    print("PhishGuard database created successfully!")
