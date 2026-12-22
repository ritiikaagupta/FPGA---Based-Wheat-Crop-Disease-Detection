
from flask import Flask, jsonify, request
from flask_cors import CORS

from utils.validation import validate_image

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]}})

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "message": "Wheat Leaf API is running."
    }), 200


@app.route("/api/model-info", methods=["GET"])
def model_info():
    return jsonify({
        "model_name": "Wheat Leaf Disease Classifier",
        "status": "not_loaded",
        "message": "Disease classification model is not configured yet."
    }), 200


@app.route("/api/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return jsonify({"detail": "No image file was uploaded."}), 400

    file = request.files["file"]

    is_valid, message = validate_image(file)

    if not is_valid:
        return jsonify({"detail": message}), 422

    return jsonify({
        "detail": "Image validation successful. Disease classification model is not configured yet."
    }), 503


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)
