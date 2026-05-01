import sqlite3

def create_db():
    conn = sqlite3.connect("feedback.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            location TEXT,
            idea TEXT
        )
    """)

    conn.commit()
    conn.close()



def save_feedback(location, idea):
    conn = sqlite3.connect("feedback.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO feedback (location, idea) VALUES (?, ?)",
        (location, idea)
    )

    conn.commit()
    conn.close()