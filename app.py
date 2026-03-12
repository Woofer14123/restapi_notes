from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB = "notes_api.db"

# initialize database
def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()

init_db()

def query_db(query, args=(), fetchone=False):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute(query, args)
    conn.commit()
    rv = c.fetchall()
    conn.close()
    return (rv[0] if rv else None) if fetchone else rv

@app.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json()
    content = data.get("content")
    if not content:
        return jsonify({"error": "Content is required"}), 400
    query_db("INSERT INTO notes (content) VALUES (?)", (content,))
    return jsonify({"message": "Note added"}), 201

@app.route("/notes", methods=["GET"])
def list_notes():
    rows = query_db("SELECT id, content, timestamp FROM notes ORDER BY id")
    notes = [{"id": r[0], "content": r[1], "timestamp": r[2]} for r in rows]
    return jsonify(notes)

@app.route("/notes/<int:note_id>", methods=["GET"])
def read_note(note_id):
    row = query_db("SELECT id, content, timestamp FROM notes WHERE id=?", (note_id,), fetchone=True)
    if row:
        return jsonify({"id": row[0], "content": row[1], "timestamp": row[2]})
    return jsonify({"error": "Note not found"}), 404

@app.route("/notes/<int:note_id>", methods=["PUT"])
def update_note(note_id):
    data = request.get_json()
    content = data.get("content")
    if not content:
        return jsonify({"error": "Content is required"}), 400
    query_db("UPDATE notes SET content=? WHERE id=?", (content, note_id))
    return jsonify({"message": "Note updated"})

@app.route("/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    query_db("DELETE FROM notes WHERE id=?", (note_id,))
    return jsonify({"message": "Note deleted"})

if __name__ == "__main__":
    app.run(debug=True)