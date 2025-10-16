import pandas as pd

# Read the original training data to see a working example
training_df = pd.read_csv("data/insuranceFraud.csv")
print("Training data info:")
print(f"Shape: {training_df.shape}")
if 'authorities_contacted' in training_df.columns:
    print(
        f"authorities_contacted unique values: {training_df['authorities_contacted'].unique()}")
    print(
        f"Missing values in authorities_contacted: {training_df['authorities_contacted'].isna().sum()}")
else:
    print("authorities_contacted column not found in training data")

print(f"\nColumns in training data: {list(training_df.columns)}")
