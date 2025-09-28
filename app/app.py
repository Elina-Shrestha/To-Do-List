from flask import Flask, render_template, request, redirect, url_for
import json
import os
from datetime import datetime

app = Flask(__name__)
TODO_FILE = "todos.json"

def load_todos():
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as file:
            return json.load(file)
    return []

def save_todos(todos):
    with open(TODO_FILE, "w") as file:
        json.dump(todos, file, indent=4)

@app.route("/", methods=["GET", "POST"])
def index():
    todos = load_todos()
    if request.method == "POST":
        task = request.form.get("task").strip()
        priority = request.form.get("priority")
        due_date = request.form.get("due_date").strip()

        if due_date:
            try:
                datetime.strptime(due_date, "%Y-%m-%d")
            except ValueError:
                due_date = ""

        if task:
            todos.append({"task": task, "done": False, "priority": priority, "due_date": due_date})
            save_todos(todos)
        return redirect(url_for("index"))

    return render_template("index.html", todos=todos)

@app.route("/done/<int:index>")
def mark_done(index):
    todos = load_todos()
    if 0 <= index < len(todos):
        todos[index]["done"] = True
        save_todos(todos)
    return redirect(url_for("index"))

@app.route("/delete/<int:index>")
def delete(index):
    todos = load_todos()
    if 0 <= index < len(todos):
        todos.pop(index)
        save_todos(todos)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
