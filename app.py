from flask import Flask, render_template, request, redirect
from datetime import datetime
import os

app = Flask(__name__)

NOTES_FILE = "notes.txt"
LOG_FILE = "/app/logs/app.log"

def write_log(message):
    os.makedirs("/app/logs", exist_ok=True)
    with open(LOG_FILE, "a") as log:
        log.write(f"{datetime.now()} - {message}\n")

def read_notes():
    if not os.path.exists(NOTES_FILE):
        return []
    with open(NOTES_FILE, "r") as f:
        return [line.strip() for line in f.readlines()]

def save_note(note):
    with open(NOTES_FILE, "a") as f:
        f.write(note + "\n")

@app.route("/")
def index():
    notes = read_notes()
    write_log("Homepage accessed")
    return render_template("index.html", notes=notes)

@app.route("/add", methods=["POST"])
def add_note():
    note = request.form.get("note")
    if note:
        save_note(note)
        write_log(f"Note added: {note}")
    return redirect("/")

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)