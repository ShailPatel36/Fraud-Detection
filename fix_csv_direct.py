import pandas as pd

# Read the file
df = pd.read_csv("Prediction_Batch_files/fraudDetection_021119920_010222.csv")

print(
    f"Before fix - Missing values: {df['authorities_contacted'].isna().sum()}")

# Fill NaN values with 'None'
df.loc[df['authorities_contacted'].isna(), 'authorities_contacted'] = 'None'

print(
    f"After fix - Missing values: {df['authorities_contacted'].isna().sum()}")

# Save the file
df.to_csv("Prediction_Batch_files/fraudDetection_021119920_010222.csv", index=False)
print("File saved successfully!")

# Verify by reading again
df_check = pd.read_csv(
    "Prediction_Batch_files/fraudDetection_021119920_010222.csv")
print(
    f"Verification - Missing values: {df_check['authorities_contacted'].isna().sum()}")
print("Unique values:", df_check['authorities_contacted'].unique())
