import pandas as pd
import sys

SCHEMA = {
    "months_as_customer": "int",
    "age": "int",
    "policy_number": "int",
    "policy_bind_date": "str",
    "policy_state": "str",
    "policy_csl": "str",
    "policy_deductable": "int",
    "policy_annual_premium": "int",
    "umbrella_limit": "int",
    "insured_zip": "int",
    "insured_sex": "str",
    "insured_education_level": "str",
    "insured_occupation": "str",
    "insured_hobbies": "str",
    "insured_relationship": "str",
    "capital-gains": "int",
    "capital-loss": "int",
    "incident_date": "str",
    "incident_type": "str",
    "collision_type": "str",
    "incident_severity": "str",
    "authorities_contacted": "str",
    "incident_state": "str",
    "incident_city": "str",
    "incident_location": "str",
    "incident_hour_of_the_day": "int",
    "number_of_vehicles_involved": "int",
    "property_damage": "str",
    "bodily_injuries": "int",
    "witnesses": "int",
    "police_report_available": "str",
    "total_claim_amount": "int",
    "injury_claim": "int",
    "property_claim": "int",
    "vehicle_claim": "int",
    "auto_make": "str",
    "auto_model": "str",
    "auto_year": "int"
}


def validate_csv(filepath):
    df = pd.read_csv(filepath)
    errors = []
    # Check column count and names
    if len(df.columns) != len(SCHEMA):
        errors.append(
            f"Column count mismatch: expected {len(SCHEMA)}, got {len(df.columns)}")
    for col in SCHEMA:
        if col not in df.columns:
            errors.append(f"Missing column: {col}")
    # Check types and missing values (allow missing values in authorities_contacted as it's expected)
    for col, dtype in SCHEMA.items():
        if col in df.columns:
            if col != "authorities_contacted" and df[col].isnull().any():
                errors.append(f"Missing values in column: {col}")
            if dtype == "int":
                if not pd.api.types.is_integer_dtype(df[col]):
                    # Try to convert
                    try:
                        df[col] = pd.to_numeric(df[col], downcast="integer")
                    except Exception:
                        errors.append(f"Non-integer values in column: {col}")
            if dtype == "str":
                if not pd.api.types.is_string_dtype(df[col]):
                    try:
                        df[col] = df[col].astype(str)
                    except Exception:
                        errors.append(f"Non-string values in column: {col}")
    if errors:
        print("Validation errors found:")
        for err in errors:
            print("-", err)
        sys.exit(1)
    print("CSV file is valid for prediction.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validate_csv.py <csv_file_path>")
        sys.exit(1)
    validate_csv(sys.argv[1])
