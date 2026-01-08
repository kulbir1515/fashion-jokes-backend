from flask import Flask, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

jokes = [
    "Why did the shirt break up with the pants? Too much waist-ing time!",
    "Fashion rule #1: If it is comfortable, it is probably not trendy.",
    "I tried to keep up with fashion… now I am just tired.",
    "My jeans and I are in a complicated relationship.",
    "Fashion designers love rips—especially in jeans and budgets."
]

@app.route("/joke")
def get_joke():
    return jsonify({"joke": random.choice(jokes)})

if __name__ == "__main__":
    app.run()
