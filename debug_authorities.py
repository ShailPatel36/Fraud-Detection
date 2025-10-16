import pandas as pd
import sys

if len(sys.argv) < 2:
    print("Usage: python debug_authorities.py <csv_file_path>")
    sys.exit(1)

csv_path = sys.argv[1]
df = pd.read_csv(csv_path)

print(f"Total rows: {len(df)}")
print(f"authorities_contacted column info:")
print(f"- Data type: {df['authorities_contacted'].dtype}")
print(f"- Null values: {df['authorities_contacted'].isnull().sum()}")
print(f"- NA values: {df['authorities_contacted'].isna().sum()}")
print(f"- Empty strings: {(df['authorities_contacted'] == '').sum()}")
print(f"- Unique values: {df['authorities_contacted'].unique()}")
print(f"- Value counts:")
print(df['authorities_contacted'].value_counts(dropna=False))
