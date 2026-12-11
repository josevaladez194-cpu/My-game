from flask import Flask, render_template, jsonify

app = Flask(__name__)

GAMES = [
    {"id": "snake", "name": "Snake", "category": "Arcade", "description": "Collect food and grow without hitting the walls or yourself.", "players": "1 player", "tag": "Classic"},
    {"id": "memory", "name": "Memory Match", "category": "Puzzle", "description": "Flip cards and find matching pairs using your memory.", "players": "1 player", "tag": "Brain"},
    {"id": "reaction", "name": "Reaction Test", "category": "Arcade", "description": "Wait for green, then click as quickly as you can.", "players": "1 player", "tag": "Quick"},
]

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/api/games")
def games():
    return jsonify(GAMES)

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
