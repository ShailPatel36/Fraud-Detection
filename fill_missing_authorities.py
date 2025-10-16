import pandas as pd
import sys

FILL_VALUE = "None"  # Change to your preferred default value

if len(sys.argv) < 2:
    print("Usage: python fill_missing_authorities.py <csv_file_path>")
    sys.exit(1)

csv_path = sys.argv[1]
df = pd.read_csv(csv_path)

if "authorities_contacted" not in df.columns:
    print("Column 'authorities_contacted' not found!")
    sys.exit(1)


# Replace empty strings and whitespace-only values with NA
df["authorities_contacted"] = df["authorities_contacted"].replace(
    r"^\s*$", pd.NA, regex=True)
missing_count = df["authorities_contacted"].isna().sum()
df["authorities_contacted"].fillna(FILL_VALUE, inplace=True)

df.to_csv(csv_path, index=False)
print(
    f"Filled {missing_count} missing values in 'authorities_contacted' with '{FILL_VALUE}'.")
