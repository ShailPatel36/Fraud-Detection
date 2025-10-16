import pandas as pd
import csv

input_file = "Prediction_Batch_files/fraudDetection_021119920_010222.csv"
output_file = "Prediction_Batch_files/fraudDetection_fixed.csv"

with open(input_file, 'r') as infile, open(output_file, 'w', newline='') as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    header = next(reader)
    authorities_col_idx = header.index('authorities_contacted')
    writer.writerow(header)

    filled_count = 0
    for row in reader:
        if authorities_col_idx < len(row) and (not row[authorities_col_idx] or row[authorities_col_idx].strip() == ''):
            row[authorities_col_idx] = 'None'
            filled_count += 1
        writer.writerow(row)

print(f"Fixed {filled_count} missing values in authorities_contacted column")
print(f"Clean file saved as {output_file}")

# Validate the new file
df = pd.read_csv(output_file)
print(
    f"Validation: Missing values in authorities_contacted = {df['authorities_contacted'].isna().sum()}")
print(f"Unique values: {df['authorities_contacted'].unique()}")
