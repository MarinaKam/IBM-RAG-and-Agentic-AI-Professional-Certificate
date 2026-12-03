import time

from flask import Flask, jsonify, render_template, request

from config import MODELS
from model import get_ai_response

app = Flask(__name__)

SYSTEM_PROMPT = "You are an AI assistant helping with customer inquiries. Provide a helpful and concise response."
@app.route("/", methods=["GET"])

def index():
    return render_template("index.html", models=MODELS)

@app.route("/generate", methods=["POST"])

def generate():
    data = request.json
    user_message = data.get("message")
    model_name = data.get("model")

    if not user_message or not model_name:
        return jsonify({"error": "Missing message or model selection"}), 400

    if model_name not in MODELS:
        return jsonify({"error": "Invalid model selection"}), 400

    start = time.time()

    try:
        result = get_ai_response(model_name, SYSTEM_PROMPT, user_message)
        result["duration"] = round(time.time() - start, 2)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
