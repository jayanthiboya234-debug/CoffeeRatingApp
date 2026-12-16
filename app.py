
from flask import Flask, render_template, request, abort, redirect, url_for
import sqlite3

app = Flask(__name__)

# Function to get all coffee items from database
def get_coffees():
    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM items ORDER BY votes DESC")
    coffees = cursor.fetchall()

    conn.close()

    return coffees


# Home page
@app.route('/')
def home():
    coffees = get_coffees()

    highest_votes = max(
        [coffee[2] for coffee in coffees],
        default=0
    )

    return render_template(
        "index.html",
        coffees=coffees,
        highest_votes=highest_votes
    )


# Voting functionality
@app.route('/vote/<int:coffee_id>', methods=['POST'])
def vote(coffee_id):

    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE items SET votes = votes + 1 WHERE id = ?",
        (coffee_id,)
    )

    if cursor.rowcount == 0:
        conn.close()
        abort(404)

    conn.commit()
    conn.close()

    return redirect(url_for('home'))


# Custom 404 error page
@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404

# Run application
if __name__ == '__main__':
    app.run(debug=True)
