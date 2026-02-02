from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

# Load trained model and vectorizer
model = joblib.load("phishing_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Trusted domains to reduce false positives
TRUSTED_DOMAINS = [
    "google.com",
    "youtube.com",
    "amazon",
    "microsoft",
    "gov.in",
    "edu"
]

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({"error": "URL not provided"}), 400

    url = data["url"].lower()

    # Rule-based whitelist check
    for domain in TRUSTED_DOMAINS:
        if domain in url:
            return jsonify({
                "result": "Safe",
                "confidence": 0.0
            })

    # ML-based prediction
    features = vectorizer.transform([url])
    phishing_prob = model.predict_proba(features)[0][1]

    # Higher threshold to reduce false positives
    if phishing_prob >= 0.75:
        result = "Phishing"
    else:
        result = "Safe"

    return jsonify({
        "result": result,
        "confidence": round(phishing_prob, 2)
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
