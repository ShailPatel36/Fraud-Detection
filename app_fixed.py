#!/usr/bin/env python3
"""
Minimal working Flask app for insurance fraud detection
"""
import os
import sys
from flask import Flask, request, render_template, Response
from flask_cors import CORS, cross_origin

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from prediction_Validation_Insertion import pred_validation
    from predictFromModel import prediction
    from training_Validation_Insertion import train_validation
    from trainingModel import trainModel
    print("✅ Modules imported successfully")
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)

app = Flask(__name__)
CORS(app)

@app.route("/", methods=['GET'])
@cross_origin()
def home():
    return render_template('index.html')



@app.route("/predict", methods=['POST'])
@cross_origin()
def predictRouteClient():
    try:
        print("🔍 Predict route called")

        # Handle file upload via form-data
        if 'file' in request.files:
            print("📁 File upload detected")
            uploaded_file = request.files['file']
            file_path = os.path.join(
                'Prediction_Batch_files', uploaded_file.filename)
            uploaded_file.save(file_path)
            path = 'Prediction_Batch_files'
            print(f"💾 File saved: {file_path}")

        # Handle form-data (default prediction button)
        elif request.form and request.form.get('filepath'):
            print("📝 Form data detected")
            path = request.form.get('filepath')
            print(f"📂 Path: {path}")

        # Handle JSON payload
        elif request.is_json and request.json.get('filepath'):
            print("🔗 JSON data detected")
            path = request.json.get('filepath')
            print(f"📂 Path: {path}")

        else:
            print("❌ No valid input provided")
            return Response("Error: No valid input provided.")

        print("🔄 Starting prediction validation...")
        pred_val = pred_validation(path)
        pred_val.prediction_validation()
        print("✅ Validation completed")

        print("🤖 Starting prediction...")
        pred = prediction(path)
        result_path = pred.predictionFromModel()
        print(f"✅ Prediction completed: {result_path}")

        return Response(f"SUCCESS: Prediction File created at {result_path}!!!")

    except ValueError as ve:
        error_msg = f"ValueError: {str(ve)}"
        print(f"❌ {error_msg}")
        return Response(f"Error: {error_msg}")

    except KeyError as ke:
        error_msg = f"KeyError: {str(ke)}"
        print(f"❌ {error_msg}")
        return Response(f"Error: {error_msg}")

    except Exception as e:
        error_msg = f"Unexpected error: {str(e)}"
        print(f"❌ {error_msg}")
        return Response(f"Error: {error_msg}")


@app.route("/health", methods=['GET'])
def health_check():
    return {"status": "healthy", "message": "Insurance Fraud Detection API is running"}


@app.route("/train", methods=['POST'])
@cross_origin()
def train_route():
    try:
        print("🔧 Train route called")

        # Determine folder path
        folder_path = None
        if request.is_json and request.json.get('folderPath'):
            folder_path = request.json.get('folderPath')
        elif request.form and request.form.get('folderPath'):
            folder_path = request.form.get('folderPath')
        else:
            # default to local training batch dir
            folder_path = 'Training_Batch_Files'

        print(f"📂 Using training folder: {folder_path}")

        # Validate and insert data
        train_val = train_validation(folder_path)
        train_val.train_validation()

        # Train models
        trainer = trainModel()
        trainer.trainingModel()

        return Response("Training successful!!")
    except Exception as e:
        err = f"Training failed: {e}"
        print(f"❌ {err}")
        return Response(err, status=500)


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5001))
    print(f"🚀 Starting Flask app on port {port}")
    print(f"🌐 Access at: http://127.0.0.1:{port}")

    try:
        app.run(host='127.0.0.1', port=port, debug=True)
    except Exception as e:
        print(f"❌ Failed to start Flask app: {e}")
        sys.exit(1)
