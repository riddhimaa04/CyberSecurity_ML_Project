from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import logging
import os   # ✅ correct place

app = Flask(__name__)
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ✅ Load model correctly
try:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(BASE_DIR, "model.pkl")

    model = joblib.load(model_path)
    logger.info("Model loaded successfully.")

except FileNotFoundError:
    model = None
    logger.error("model.pkl not found.")

EXPECTED_FIELDS = [
    "network_packet_size",
    "protocol_type",
    "login_attempts",
    "session_duration",
    "encryption_used",
    "ip_reputation_score",
    "failed_logins",
    "browser_type",
    "unusual_time_access"
]

@app.route("/")
def home():
    return jsonify({"status": "running"})

@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return jsonify({"error": "Model not loaded"}), 500

    data = request.get_json()
    print("Received:", data)

    # Check missing fields
    missing = [f for f in EXPECTED_FIELDS if f not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {missing}"}), 400

    try:
        # Convert numbers
        data["network_packet_size"] = float(data["network_packet_size"])
        data["login_attempts"] = float(data["login_attempts"])
        data["session_duration"] = float(data["session_duration"])
        data["ip_reputation_score"] = float(data["ip_reputation_score"])
        data["failed_logins"] = float(data["failed_logins"])
        data["unusual_time_access"] = float(data["unusual_time_access"])

        # Convert text to lowercase
        data["protocol_type"] = data["protocol_type"].lower()
        data["encryption_used"] = data["encryption_used"].lower()
        data["browser_type"] = data["browser_type"].lower()

        df = pd.DataFrame([data])[EXPECTED_FIELDS]

        prediction = model.predict(df)[0]
        print("Prediction:", prediction)

        result = "Attack" if prediction == 1 else "No Attack"

        return jsonify({"prediction": result})

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)