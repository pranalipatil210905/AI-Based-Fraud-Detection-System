import joblib
import numpy as np
import re

from config import (
    EMAIL_MODEL_PATH,
    VECTORIZER_PATH,
    CREDITCARD_MODEL_PATH
)

# ================= LOAD MODELS =================

email_model = joblib.load(
    EMAIL_MODEL_PATH
)

vectorizer = joblib.load(
    VECTORIZER_PATH
)

credit_model = joblib.load(
    CREDITCARD_MODEL_PATH
)

# ================= EMAIL PREDICTION =================

def predict_email(message):

    message_vector = vectorizer.transform([message])

    prediction = email_model.predict(message_vector)[0]

    if prediction == 1:
        return "Spam Message Detected"

    else:
        return "Safe Message"


# ================= CREDIT CARD PREDICTION =================

def predict_creditcard(values):

    values = np.array(values).reshape(1, -1)

    prediction = credit_model.predict(values)[0]

    if prediction == 1:
        return "Fraud Transaction Detected"

    else:
        return "Normal Transaction"


# ================= URL SCAM DETECTION =================

def predict_url(url):

    suspicious_keywords = [
        "login",
        "verify",
        "bank",
        "free",
        "gift",
        "bonus",
        "secure",
        "wallet",
        "crypto",
        "update"
    ]

    suspicious_domains = [
        ".xyz",
        ".ru",
        ".tk",
        ".top"
    ]

    is_scam = False

    # CHECK SUSPICIOUS KEYWORDS
    for word in suspicious_keywords:

        if word in url.lower():
            is_scam = True

    # CHECK SUSPICIOUS DOMAINS
    for domain in suspicious_domains:

        if domain in url.lower():
            is_scam = True

    # CHECK IP ADDRESS URL
    ip_pattern = r'http[s]?://\d+\.\d+\.\d+\.\d+'

    if re.match(ip_pattern, url):
        is_scam = True

    # FINAL RESULT
    if is_scam:

        return "⚠️ Scam / Phishing URL Detected"

    else:

        return "✅ Safe URL"
