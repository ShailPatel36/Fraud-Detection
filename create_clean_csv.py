import pandas as pd
import numpy as np

# Read the CSV
df = pd.read_csv("Prediction_Batch_files/fraudDetection_021119920_010222.csv")

print(f"Original missing values: {df['authorities_contacted'].isna().sum()}")

# Replace NaN with 'None' string
df['authorities_contacted'] = df['authorities_contacted'].replace(
    np.nan, 'None')

print(
    f"After replacement missing values: {df['authorities_contacted'].isna().sum()}")

# Save to a new file
df.to_csv("Prediction_Batch_files/fraudDetection_clean.csv", index=False)
print("Clean file saved as fraudDetection_clean.csv")

# Verify the new file
df_verify = pd.read_csv("Prediction_Batch_files/fraudDetection_clean.csv")
print(
    f"Verification - missing values: {df_verify['authorities_contacted'].isna().sum()}")
print("Unique values:", df_verify['authorities_contacted'].unique())
