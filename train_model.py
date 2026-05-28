import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from preprocess import preprocess_email, preprocess_creditcard

from config import (
    MODEL_DIR,
    EMAIL_DATASET_PATH,
    CREDITCARD_DATASET_PATH,
    EMAIL_MODEL_PATH,
    VECTORIZER_PATH,
    CREDITCARD_MODEL_PATH
)

# ======================================================
# CREATE MODELS FOLDER
# ======================================================

os.makedirs(MODEL_DIR, exist_ok=True)

# ======================================================
# LOAD EMAIL DATASET
# ======================================================

print("Loading Email Dataset...")

# Try reading comma-separated
try:
    email_df = pd.read_csv(
        EMAIL_DATASET_PATH,
        encoding='latin-1'
    )
except:
    # Try semicolon-separated
    email_df = pd.read_csv(
        EMAIL_DATASET_PATH,
        sep=';',
        encoding='latin-1'
    )

print("Columns Found:")
print(email_df.columns)

print(email_df.head())

# ======================================================
# PREPROCESS EMAIL DATA
# ======================================================

email_df = preprocess_email(email_df)

print("Processed Data:")
print(email_df.head())

# ======================================================
# CHECK EMPTY DATA
# ======================================================

if email_df.empty:
    raise ValueError(
        "Email dataset is empty after preprocessing"
    )

X = email_df['text']
y = email_df['label']

# ======================================================
# TF-IDF VECTORIZATION
# ======================================================

vectorizer = TfidfVectorizer()

X_vectorized = vectorizer.fit_transform(X)

# ======================================================
# TRAIN TEST SPLIT
# ======================================================

X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized,
    y,
    test_size=0.2,
    random_state=42
)

# ======================================================
# TRAIN EMAIL MODEL
# ======================================================

email_model = LogisticRegression()

email_model.fit(X_train, y_train)

y_pred = email_model.predict(X_test)

print(
    "Spam Detection Accuracy:",
    accuracy_score(y_test, y_pred) * 100
)

# ======================================================
# SAVE EMAIL MODEL
# ======================================================

joblib.dump(email_model, EMAIL_MODEL_PATH)

joblib.dump(vectorizer, VECTORIZER_PATH)

print("Email model saved successfully!")

# ======================================================
# CREDIT CARD MODEL
# ======================================================

print("Loading Credit Card Dataset...")

credit_df = pd.read_csv(CREDITCARD_DATASET_PATH)

credit_df = preprocess_creditcard(credit_df)

X_credit = credit_df.drop("Class", axis=1)

y_credit = credit_df["Class"]

X_train, X_test, y_train, y_test = train_test_split(
    X_credit,
    y_credit,
    test_size=0.2,
    random_state=42
)

credit_model = RandomForestClassifier(
    n_estimators=50
)

credit_model.fit(X_train, y_train)

y_pred = credit_model.predict(X_test)

print(
    "Credit Card Fraud Accuracy:",
    accuracy_score(y_test, y_pred) * 100
)

# ======================================================
# SAVE CREDIT CARD MODEL
# ======================================================

joblib.dump(
    credit_model,
    CREDITCARD_MODEL_PATH
)

print("Credit Card model saved successfully!")