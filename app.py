"""Small sample service written to pass the VEDASecure GitHub checks (VED-696)."""
import sqlite3

from flask import Flask, abort, jsonify
from markupsafe import escape

app = Flask(__name__)
DATABASE = "items.db"


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.execute("CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY, name TEXT)")
    return connection


@app.get("/hello/<name>")
def hello(name):
    # Output is escaped, so user input cannot inject HTML.
    return f"<h1>Hello {escape(name)}</h1>"


@app.get("/items/<int:item_id>")
def get_item(item_id):
    # Parameterised query: user input is never concatenated into SQL.
    with get_connection() as connection:
        row = connection.execute("SELECT id, name FROM items WHERE id = ?", (item_id,)).fetchone()
    if row is None:
        abort(404)
    return jsonify({"id": row[0], "name": row[1]})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
