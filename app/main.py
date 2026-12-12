import joblib
from fastapi import FastAPI
from app.schemas import EmailRequest
from pathlib import Path

app = FastAPI(title="Email Spam Detection API")

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

svm_model = joblib.load(
    MODEL_DIR / "spam_classifier.joblib"
)

tfidf = joblib.load(
    MODEL_DIR / "tfidf_vectorizer.joblib"
)

@app.get("/")
def root():
    return {"message": "Email Spam Detection API is running"}


@app.post("/predict")
def predict_email(data: EmailRequest):

    email_vector = tfidf.transform([data.text])

    prediction = svm_model.predict(email_vector)[0]

    return {
        "prediction": prediction,
        "is_spam": bool(prediction == "spam")
    }