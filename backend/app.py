from dotenv import load_dotenv

load_dotenv()

from flask import Flask, request, jsonify
from flask_cors import CORS

from agent import run_agent

app = Flask(__name__)

CORS(app)


@app.route("/")
def home():
    return "Flask Working"


@app.post("/chat")
def chat():

    data = request.get_json()

    message = data.get("message", "")

    reply = run_agent(message)

    return jsonify({
        "reply": reply
    })


if __name__ == "__main__":
    app.run(debug=True)