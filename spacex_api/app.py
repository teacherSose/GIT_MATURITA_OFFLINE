from flask import Flask, jsonify
import json

app = Flask(__name__)


@app.route("/v4/rockets")
def launches():

    with open("data/rockets.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    return jsonify(data)


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=False, port=5010)
