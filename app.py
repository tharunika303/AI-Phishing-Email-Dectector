from flask import Flask, request, jsonify, send_from_directory
import joblib
import os

app = Flask(__name__)

# Load trained AI model
model = joblib.load("phishing_model.pkl")


@app.route("/")
def home():
    return send_from_directory(".", "index.html")
@app.route("/style.css")
def css():
    return send_from_directory(".", "style.css")


@app.route("/script.js")
def javascript():
    return send_from_directory(".", "script.js")


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()
    email = data.get("email", "").strip()

    if not email:
        return jsonify({"error": "Please enter an email."}), 400

    # AI prediction
    prediction = int(model.predict([email])[0])

    probabilities = model.predict_proba([email])[0]
    risk_score = round(float(probabilities[1]) * 100)

    if prediction == 1:
        result = "Phishing Suspected"
    else:
        result = "Likely Legitimate"

    return jsonify({
        "result": result,
        "risk_score": risk_score,
        "explanation": "Prediction based on the trained ML model."
    })


if __name__ == "__main__":
    app.run(debug=True)