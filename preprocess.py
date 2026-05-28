import pandas as pd

# ======================================================
# EMAIL PREPROCESS
# ======================================================

def preprocess_email(df):

    print("Dataset Columns:", df.columns)

    # Handle different dataset formats

    if 'Category' in df.columns and 'Message' in df.columns:

        df = df.rename(columns={
            'Category': 'label',
            'Message': 'text'
        })

    elif 'v1' in df.columns and 'v2' in df.columns:

        df = df.rename(columns={
            'v1': 'label',
            'v2': 'text'
        })

    elif 'label' in df.columns and 'text' in df.columns:

        pass

    else:
        raise ValueError(
            "Dataset columns not recognized"
        )

    # Convert labels

    df['label'] = df['label'].map({
        'ham': 0,
        'spam': 1
    })

    # Keep required columns

    df = df[['text', 'label']]

    # Remove null values

    df = df.dropna()

    # Remove empty text

    df['text'] = df['text'].astype(str)

    df = df[df['text'].str.strip() != ""]

    return df


# ======================================================
# CREDIT CARD PREPROCESS
# ======================================================

def preprocess_creditcard(df):

    df = df.dropna()

    return df