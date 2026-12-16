
import sqlite3

def create_database():
    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            votes INTEGER DEFAULT 0
        )
    """)

    # Add coffee names
    cursor.execute("SELECT COUNT(*) FROM items")
    count = cursor.fetchone()[0]

    if count == 0:
        coffees = [
            ("Cappuccino", 0),
            ("Latte", 0),
            ("Espresso", 0),
            ("Mocha", 0),
            ("Americano", 0),
            ("Cold Coffee", 0)
        ]

        cursor.executemany(
            "INSERT INTO items (name, votes) VALUES (?, ?)",
            coffees
        )

    conn.commit()
    conn.close()

    print("Coffee items added successfully!")

if __name__ == "__main__":
    create_database()

