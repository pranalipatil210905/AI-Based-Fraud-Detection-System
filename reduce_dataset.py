import pandas as pd

# Read dataset safely
df = pd.read_csv(
    "datasets/creditcard.csv",
    on_bad_lines='skip'
)

# Take 20000 random rows
small_df = df.sample(n=20000, random_state=42)

# Save smaller dataset
small_df.to_csv(
    "datasets/creditcard_small.csv",
    index=False
)

print("New smaller dataset created")