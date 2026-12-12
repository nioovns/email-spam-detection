# Automated Email Spam Detection System

An end-to-end Email Spam Detection system built using Machine Learning, FastAPI, and n8n. The system automatically analyzes incoming emails, classifies them as Spam or Ham, and performs actions based on the prediction.

## Project Overview

This project combines a Machine Learning classification model with an API and workflow automation to detect spam emails automatically.

The system:
- Retrieves incoming emails using Gmail Trigger in n8n.
- Extracts the email subject and body.
- Sends the email text to a FastAPI prediction endpoint.
- Classifies the email as Spam or Ham.
- Adds the Gmail Spam label to detected spam emails.
- Sends a Telegram notification for non-spam emails.
- Logs prediction results in Google Sheets.

## System Architecture

```text
Gmail Trigger
     |
Get Email Message
     |
Extract Subject and Body
     |
FastAPI Prediction API
     |
Machine Learning Model
     |
Spam / Ham Classification
     |
    IF Node
   /       \
Spam       Ham
 |           |
Add Gmail   Send Telegram
Label       Notification
   \         /
    Google Sheets
       Logging
```

## Technologies Used

- Python
- Scikit-learn
- TF-IDF
- Linear Support Vector Machine (SVM)
- FastAPI
- n8n
- Gmail API
- Telegram
- Google Sheets
- Joblib

## Machine Learning

The model was trained using the
[Enron Spam Dataset](https://github.com/MWiechmann/enron_spam_data).

### Preprocessing
- Combined email subjects and message bodies.
- Handled missing values.
- Removed exact and normalized duplicate emails.
- Applied TF-IDF vectorization.
- Used stratified train, validation, and test splits.

### Model Selection

Several classification algorithms were evaluated:
- Logistic Regression
- Multinomial Naive Bayes
- Linear SVM

Linear SVM was selected based on validation performance.

### Test Results

The final model was evaluated on an independent test set of 4,521 emails.

| Metric | Score |
|---|---:|
| Accuracy | 99.00% |
| Spam Precision | 98.55% |
| Spam Recall | 99.50% |
| Spam F1-score | 99.02% |

## FastAPI

The trained model and TF-IDF vectorizer are loaded by the FastAPI application.

### Prediction Endpoint

`POST /predict`

Example request:

```json
{
  "text": "Congratulations! You have won a prize."
}
```

Example response:

```json
{
  "prediction": "spam",
  "is_spam": true
}
```

### API Documentation

The interactive API documentation is available at:

https://email-spam-detection-api-kj5j.onrender.com/docs

## n8n Automation

The n8n workflow connects Gmail, the FastAPI endpoint, Telegram, and Google Sheets.

The workflow automatically processes incoming emails and routes them according to the model's prediction.

## Workflow Setup

The n8n workflow is provided in:

`n8n/email_spam_detection_workflow.json`

To use this workflow in your own n8n instance:

1. Import the workflow JSON file into n8n.
2. Configure your Gmail OAuth2 credentials.
3. Configure your Telegram Bot API credentials.
4. Configure your Google Sheets OAuth2 credentials.
5. Select your own Google Spreadsheet and the target worksheet.
6. Set your Telegram Chat ID.
7. Update the FastAPI endpoint URL if you are using a different deployment.

**Important Notes:**
- The exported workflow does not include personal credentials or API tokens.
- Replace placeholder values such as `YOUR_TELEGRAM_CHAT_ID` and `YOUR_GOOGLE_SHEET_ID` with your own configuration.
- Credentials must be configured directly in n8n.
- Never commit API keys, access tokens, personal credentials, or private account information to GitHub.

## Workflow Preview

The following screenshot shows the complete n8n automation workflow, including email retrieval, spam classification, conditional routing, and notification/logging.

![n8n Workflow](screenshots/n8n-workflow.png)

## Project Structure

```text
email-spam-detection/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── schemas.py
│
├── models/
│   ├── spam_classifier.joblib
│   └── tfidf_vectorizer.joblib
│
├── notebooks/
│   └── email_spam_detection.ipynb
│
├── n8n/
│   └── email_spam_detection_workflow.json
│
├── screenshots/
│   └── n8n-workflow.png
│
├── requirements.txt
├── Procfile
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/nioovns/email-spam-detection.git
cd email-spam-detection
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the API:

```bash
uvicorn app.main:app --reload
```

Open the API documentation:

`http://127.0.0.1:8000/docs`

## Deployment

The FastAPI application is deployed on Render.

- API URL: https://email-spam-detection-api-kj5j.onrender.com
- API Documentation: https://email-spam-detection-api-kj5j.onrender.com/docs

## Future Improvements

- Add more diverse email datasets.
- Monitor model performance over time.
- Improve handling of suspicious or ambiguous emails.
- Add a dedicated review process for uncertain predictions.
