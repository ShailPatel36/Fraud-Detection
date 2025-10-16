#!/usr/bin/env python3
"""
One-goal solution to fix the prediction error completely
"""
import os
import sys
import pandas as pd
from pathlib import Path


def comprehensive_prediction_fix():
    """Fix all prediction issues in one go"""

    print("🔧 COMPREHENSIVE PREDICTION FIX")
    print("=" * 50)

    # Step 1: Fix the CSV file
    csv_path = "Prediction_Batch_files/fraudDetection_021119920_010222.csv"

    if not os.path.exists(csv_path):
        print(f"❌ Error: {csv_path} not found!")
        return False

    print(f"📁 Processing CSV file: {csv_path}")

    try:
        # Read the CSV with error handling
        df = pd.read_csv(csv_path)
        print(f"✅ CSV loaded successfully. Shape: {df.shape}")

        # Check for missing values in all columns
        missing_info = df.isnull().sum()
        missing_columns = missing_info[missing_info > 0]

        if len(missing_columns) > 0:
            print(f"📊 Found missing values in columns:")
            for col, count in missing_columns.items():
                print(f"   - {col}: {count} missing values")

            # Fill missing values appropriately
            for col in df.columns:
                if df[col].dtype == 'object':  # String columns
                    df[col] = df[col].fillna('None')
                else:  # Numeric columns
                    df[col] = df[col].fillna(0)

            print("✅ All missing values filled")
        else:
            print("✅ No missing values found")

        # Save the cleaned file
        backup_path = csv_path + ".backup"
        if not os.path.exists(backup_path):
            df_original = pd.read_csv(csv_path)
            df_original.to_csv(backup_path, index=False)
            print(f"💾 Backup created: {backup_path}")

        df.to_csv(csv_path, index=False)
        print("✅ Clean CSV saved")

    except Exception as e:
        print(f"❌ Error processing CSV: {e}")
        return False

    # Step 2: Test Flask app components
    print("\n🧪 TESTING PREDICTION COMPONENTS")
    print("=" * 50)

    try:
        # Test imports
        from prediction_Validation_Insertion import pred_validation
        from predictFromModel import prediction
        print("✅ Prediction modules imported successfully")

        # Test validation
        pred_val = pred_validation("Prediction_Batch_files")
        print("✅ Prediction validation object created")

        # Test prediction object
        pred_obj = prediction("Prediction_Batch_files")
        print("✅ Prediction object created")

    except Exception as e:
        print(f"❌ Error testing components: {e}")
        return False

    # Step 3: Create a simple test endpoint
    print("\n🌐 CREATING TEST ENDPOINT")
    print("=" * 50)

    test_script = '''
import sys
import os
sys.path.append(os.getcwd())

from flask import Flask, request, Response
from flask_cors import CORS, cross_origin
from prediction_Validation_Insertion import pred_validation
from predictFromModel import prediction

app = Flask(__name__)
CORS(app)

@app.route("/", methods=['GET'])
def home():
    return "Insurance Fraud Detection API is running!"

@app.route("/test-predict", methods=['POST'])
@cross_origin()
def test_predict():
    try:
        path = "Prediction_Batch_files"
        pred_val = pred_validation(path)
        pred_val.prediction_validation()
        pred = prediction(path)
        result_path = pred.predictionFromModel()
        return Response(f"SUCCESS: Prediction completed! File: {result_path}")
    except Exception as e:
        return Response(f"ERROR: {str(e)}")

if __name__ == "__main__":
    print("Starting test server on http://localhost:5002")
    app.run(port=5002, debug=True)
'''

    with open("test_prediction.py", "w") as f:
        f.write(test_script)

    print("✅ Test endpoint created: test_prediction.py")

    # Step 4: Instructions
    print("\n📋 NEXT STEPS")
    print("=" * 50)
    print("1. Run the test server:")
    print("   python test_prediction.py")
    print()
    print("2. Test prediction in another terminal:")
    print("   curl -X POST http://localhost:5002/test-predict")
    print()
    print("3. If test works, your main Flask app should work too!")
    print("   python main.py")
    print()
    print("4. Upload your CSV file through the web interface")

    return True


if __name__ == "__main__":
    success = comprehensive_prediction_fix()
    if success:
        print("\n🎉 COMPREHENSIVE FIX COMPLETED!")
    else:
        print("\n💥 FIX FAILED!")
        sys.exit(1)
