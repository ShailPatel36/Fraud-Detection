import pandas as pd
import sys

FILL_VALUE = "None"

if len(sys.argv) < 2:
    print("Usage: python fix_authorities_final.py <csv_file_path>")
    sys.exit(1)

csv_path = sys.argv[1]
df = pd.read_csv(csv_path)

if "authorities_contacted" not in df.columns:
    print("Column 'authorities_contacted' not found!")
    sys.exit(1)

# Count missing values before
missing_before = df["authorities_contacted"].isna().sum()
print(f"Missing values before: {missing_before}")

# Fill missing values properly
df["authorities_contacted"] = df["authorities_contacted"].fillna(FILL_VALUE)

# Count missing values after
missing_after = df["authorities_contacted"].isna().sum()
print(f"Missing values after: {missing_after}")

# Save the file
df.to_csv(csv_path, index=False)
print(f"Successfully filled {missing_before} missing values with '{FILL_VALUE}'.")
print("File saved.")