from flask import Flask, render_template, request, redirect, url_for
import json

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    with open("ideas.json") as r:
        ideas = json.load(r)
        ideas = sorted(ideas, key=lambda x: x["votes"], reverse=True)
    return render_template("index.html", ideas=ideas)

@app.route("/add-idea", methods=["POST"])
def add_idea():
    new_idea = request.form.get("idea")
    if new_idea:
        with open("ideas.json") as r:
            ideas = json.load(r)
            next_id = max([idea.get("id", 0) for idea in ideas]) + 1
        ideas.append({"idea": new_idea, "votes": 0, "id": next_id})
        with open("ideas.json", "w") as f:
            json.dump(ideas, f, indent=4)
    return redirect(url_for("index"))

@app.route("/vote/<int:idea_id>", methods=["POST"])
def vote(idea_id):
    with open("ideas.json") as r:
        ideas = json.load(r)
    for idea in ideas:
        if idea["id"] == idea_id:
            idea["votes"] += 1
            break
    with open("ideas.json", "w") as f:
        json.dump(ideas, f, indent=4)
    return redirect(url_for("index"))

@app.route("/delete-idea/<int:idea_id>", methods=["POST"])
def delete_idea(idea_id):
    with open("ideas.json") as r:
        ideas = json.load(r)
    ideas = [idea for idea in ideas if idea["id"] != idea_id]
    with open("ideas.json", "w") as f:
        json.dump(ideas, f, indent=4)
    return redirect(url_for("index"))
