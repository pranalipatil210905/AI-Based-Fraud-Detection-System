import os

# ================= BASE DIRECTORY =================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ================= DATASET DIRECTORY =================

DATASET_DIR = os.path.join(BASE_DIR, "..", "datasets")

# ================= DATASET PATHS =================

EMAIL_DATASET_PATH = os.path.join(
    DATASET_DIR,
    "email.csv"
)

CREDITCARD_DATASET_PATH = os.path.join(
    DATASET_DIR,
    "creditcard.csv"
)

# ================= MODEL DIRECTORY =================

MODEL_DIR = os.path.join(BASE_DIR, "..", "models")

# ================= MODEL PATHS =================

EMAIL_MODEL_PATH = os.path.join(
    MODEL_DIR,
    "email_model.pkl"
)

VECTORIZER_PATH = os.path.join(
    MODEL_DIR,
    "vectorizer.pkl"
)

CREDITCARD_MODEL_PATH = os.path.join(
    MODEL_DIR,
    "creditcard_model.pkl"
)