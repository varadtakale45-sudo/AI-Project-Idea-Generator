from flask import Flask, request, jsonify, send_from_directory
from recommender import get_recommendations

app = Flask(__name__)


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/style.css")
def style():
    return send_from_directory(".", "style.css")


@app.route("/script.js")
def script():
    return send_from_directory(".", "script.js")


@app.route("/recommend", methods=["POST"])
def recommend():

    data = request.get_json()

    language = data["language"]
    skill = data["skill"]
    interest = data["interest"]
    goal = data["goal"]

    projects = get_recommendations(
        language,
        skill,
        interest,
        goal
    )

    return jsonify(projects)


@app.route("/health")
def health():

    return jsonify({
        "status": "Running"
    })


if __name__ == "__main__":

    app.run(debug=True)