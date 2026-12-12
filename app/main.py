import joblib
from fastapi import FastAPI
from app.schemas import EmailRequest

app = FastAPI(title="Email Spam Detection API")

MODEL_DIR = "models"

svm_model = joblib.load(
    f"{MODEL_DIR}/spam_classifier.joblib"
)

tfidf = joblib.load(
    f"{MODEL_DIR}/tfidf_vectorizer.joblib"
)


@app.get("/")
def root():
    return {"message": "Email Spam Detection API is running"}


@app.post("/predict")
def predict_email(data: EmailRequest):

    email_vector = tfidf.transform([data.text])

    prediction = svm_model.predict(email_vector)[0]

    return {
        "prediction": prediction
    }