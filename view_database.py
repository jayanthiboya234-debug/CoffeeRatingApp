
import sqlite3

conn = sqlite3.connect("coffee.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM items")

coffees = cursor.fetchall()

for coffee in coffees:
    print(coffee)

conn.close()
