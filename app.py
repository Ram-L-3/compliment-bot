import random
from flask import Flask, jsonify

app = Flask(__name__)

COMPLIMENTS = [
    "Your code compiles on the first try. Suspicious, but impressive.",
    "You make 'it works on my machine' sound like a lifestyle.",
    "Your commit messages are poetry. Short, mysterious poetry.",
    "You deploy on Fridays and still sleep well. Legend.",
    "Even the linter is quietly proud of you.",
]

def get_compliment():
    return random.choice(COMPLIMENTS)

@app.route("/")
def home():
    return f"<h1>{get_compliment()}</h1><p>Refresh for another one.</p>"

@app.route("/api/compliment")
def api_compliment():
    return jsonify({"compliment": get_compliment()})

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)