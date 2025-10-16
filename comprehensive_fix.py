import pandas as pd

# Read the CSV file
df = pd.read_csv("Prediction_Batch_files/fraudDetection_021119920_010222.csv")

print("Before fixing:")
print(f"Shape: {df.shape}")
print(
    f"Missing values in authorities_contacted: {df['authorities_contacted'].isna().sum()}")
print(
    f"Unique values in authorities_contacted: {df['authorities_contacted'].unique()}")

# Fill missing values in ALL columns that might have NaN
for col in df.columns:
    if df[col].dtype == 'object':  # String columns
        df[col] = df[col].fillna('None')
    else:  # Numeric columns
        df[col] = df[col].fillna(0)

print("\nAfter fixing:")
print(
    f"Missing values in authorities_contacted: {df['authorities_contacted'].isna().sum()}")
print(
    f"Unique values in authorities_contacted: {df['authorities_contacted'].unique()}")

# Save the cleaned file
df.to_csv("Prediction_Batch_files/fraudDetection_completely_clean.csv", index=False)
print("\nSaved as fraudDetection_completely_clean.csv")

# Test the file
print("\nTesting the cleaned file:")
df_test = pd.read_csv(
    "Prediction_Batch_files/fraudDetection_completely_clean.csv")
print(
    f"Test - Missing values in authorities_contacted: {df_test['authorities_contacted'].isna().sum()}")
total_missing = df_test.isna().sum().sum()
print(f"Total missing values in entire dataset: {total_missing}")
