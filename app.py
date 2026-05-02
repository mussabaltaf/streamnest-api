from flask import Flask, jsonify

app = Flask(__name__)

catalog = [
    {"content_id": "C001", "title": "Dark Forest", "genre": "Thriller", "duration_min": 120},
    {"content_id": "C002", "title": "Ocean Dreams", "genre": "Documentary", "duration_min": 90},
    {"content_id": "C003", "title": "Code Red", "genre": "Action", "duration_min": 110},
]

@app.route("/")
def home():
    return jsonify({"message": "StreamNest API is running!", "status": "ok"})

@app.route("/catalog")
def get_catalog():
    return jsonify({"total": len(catalog), "content": catalog})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
