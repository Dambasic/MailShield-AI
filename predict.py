import joblib
from utils.preprocessing import transform_text

# Load saved model and vectorizer
model = joblib.load("models/model.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")


def predict_email(message):

    # Preprocess
    processed = transform_text(message)

    # Vectorize
    vector = vectorizer.transform([processed])

    # Prediction
    prediction = model.predict(vector)[0]

    # Probability (only for models that support it)
    confidence = None

    if hasattr(model, "predict_proba"):
        confidence = model.predict_proba(vector).max() * 100

    return prediction, confidence