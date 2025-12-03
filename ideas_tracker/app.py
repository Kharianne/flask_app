from flask import Flask, render_template, request, redirect, url_for
import sqlite3

DATABASE = "ideas.db"

class ConnectionContextManager:
    def __enter__(self):
        self.conn = sqlite3.connect(DATABASE)
        self.conn.row_factory = sqlite3.Row
        return self.conn

    def __exit__(self, exc_type, exc_value, traceback):
        self.conn.close()


def init_db():
    with ConnectionContextManager() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS ideas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                idea TEXT NOT NULL,
                votes INTEGER NOT NULL DEFAULT 0
            )
        """)

app = Flask(__name__)
init_db()

@app.route("/", methods=["GET"])
def index():
    with ConnectionContextManager() as conn:
        ideas = conn.execute("SELECT * FROM ideas ORDER BY votes DESC").fetchall()
    print(ideas)
    return render_template("index.html", ideas=ideas)

@app.route("/add-idea", methods=["POST"])
def add_idea():
    new_idea = request.form.get("idea")
    if new_idea:
        with ConnectionContextManager() as conn:
            conn.execute("INSERT INTO ideas (idea) VALUES (?)", (new_idea,))
            conn.commit()
    return redirect(url_for("index"))

@app.route("/vote/<int:idea_id>", methods=["POST"])
def vote(idea_id):
    with ConnectionContextManager() as conn:
        conn.execute("UPDATE ideas SET votes = votes + 1 WHERE id = ?", (idea_id,))
        conn.commit()
    return redirect(url_for("index"))

@app.route("/delete-idea/<int:idea_id>", methods=["POST"])
def delete_idea(idea_id):
    with ConnectionContextManager() as conn:
        conn.execute("DELETE FROM ideas WHERE id = ?", (idea_id,))
        conn.commit()
    return redirect(url_for("index"))
