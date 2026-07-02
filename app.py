from flask import Flask, render_template, request, jsonify
from predict import predict_email

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    message = data["message"]

    prediction, confidence = predict_email(message)

    result = "Spam" if prediction == 1 else "Not Spam"

    return jsonify({
        "prediction": result,
        "confidence": round(confidence, 2) if confidence else None
    })


if __name__ == "__main__":
    app.run(debug=True)

    