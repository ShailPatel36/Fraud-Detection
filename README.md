# Insurance Fraud Detection

This repository contains an end-to-end workflow for detecting fraudulent insurance claims. It bundles data validation, preprocessing, model training, batch prediction, and a Flask web interface so analysts can retrain models and score new data with minimal setup.

## Core Features
- **Data validation** – Schema-driven checks for both training and prediction batches before they enter the pipeline.
- **Automated preprocessing** – Cleaning, clustering, feature engineering, and scaling routines tailored to the fraud dataset.
- **Model selection** – Automated hyper-parameter tuning across multiple algorithms (XGBoost, SVM, etc.) with the best model persisted for reuse.
- **Batch prediction** – Dedicated routines to score entire CSV batches and persist outputs for downstream analysis.
- **Flask UI & API** – A lightweight dashboard to trigger predictions from the browser and REST endpoints (`/train`, `/predict`) for automation.
- **Monitoring hooks** – Integrates with `flask_monitoringdashboard` to observe runtime performance when deployed.

## Project Layout

```
fraudDetection/
├── main.py                              # Flask entry point
├── templates/index.html                 # Web UI for batch predictions
├── data/                                # Source data used during experimentation
├── Prediction_Batch_files/              # Sample prediction-ready CSVs
├── Training_Batch_Files/                # Example training data
├── data_ingestion/, data_preprocessing/ # ETL helpers
├── Training_Raw_data_validation/        # Validation logic for training batches
├── Prediction_Raw_Data_Validation/      # Validation logic for prediction batches
├── best_model_finder/                   # Model tuner & selection utilities
├── models/                              # Saved model artifacts (KMeans, SVM, XGBoost)
└── documentation/                       # Project docs & notebooks
```

## Getting Started

### Prerequisites
- Python 3.8+ (tested with CPython)
- Git, pip, and (optionally) a virtual environment tool such as `venv` or `conda`

### Installation
```bash
git clone https://github.com/ShailPatel36/Fraud-Detection.git
cd Fraud-Detection/code/fraudDetection
python -m venv .venv        # optional but recommended
.venv\Scripts\activate      # Windows
# source .venv/bin/activate # macOS / Linux
pip install --upgrade pip
pip install -r requirements.txt
```

### Running the Flask App
```bash
python main.py
```
By default the app listens on port `5001`. Browse to `http://127.0.0.1:5001` to open the UI.

*Optional*: set `PORT` in the environment if you need a different port (useful for deployment platforms like Heroku where a `Procfile` is supplied).

### Triggering Predictions
1. Place the CSV you want to score inside `Prediction_Batch_files/` or provide an absolute path accessible to the server.
2. Use the web UI or call the API:
   ```bash
   curl -X POST http://127.0.0.1:5001/predict \
        -H "Content-Type: application/json" \
        -d "{\"filepath\": \"Prediction_Batch_files/fraudDetection_clean.csv\"}"
   ```
3. The routine validates the input, runs the best model, and writes results to `Prediction_Output_File/Predictions.csv`. The response contains the generated file path.

### Training the Model
Send a JSON payload pointing to the folder that holds new training batches:
```bash
curl -X POST http://127.0.0.1:5001/train \
     -H "Content-Type: application/json" \
     -d "{\"folderPath\": \"Training_Batch_Files\"}"
```
The pipeline will:
1. Validate raw files against `schema_training.json`.
2. Clean and transform the data.
3. Tune and select the best-performing model.
4. Persist the model artifacts inside `models/` for subsequent predictions.

## Data Contracts
- **`schema_training.json` / `schema_prediction.json`** define the expected columns, data types, and counts. Adjust these if your datasets change.
- Validation errors are logged under `Training_Logs/` and `Prediction_Logs/` (excluded from git via `.gitignore`).

## Deployment Notes
- The repository ships with a `Procfile` for easy deployment to Heroku or other PaaS providers; ensure environment variables (such as `PORT`) are supplied by the platform.
- `flask_monitoringdashboard` is enabled in `main.py`. When deployed, visit `/dashboard` (default) to monitor endpoint performance.
- Large artifacts (models, logs, generated CSVs) are ignored by git but will be produced at runtime. Persist them to cloud storage if required for production auditing.

## Troubleshooting
- **415 Unsupported Media Type**: The `/predict` and `/train` endpoints expect JSON bodies. Ensure requests include `Content-Type: application/json`.
- **Validation failures**: Check the respective logs to see which rows or files were rejected. Update schemas or cleanse data accordingly.
- **Model not updating**: Confirm that new training batches are placed in the folder referenced by `folderPath` and that there are no validation errors.

## Contributing
1. Fork the repository and create a feature branch.
2. Ensure linting/tests pass (add tests if introducing new logic).
3. Open a pull request summarizing the change and its impact.

## License
No explicit license file is present. Please contact the repository owner if you plan to use this code in production or redistribute derivations.
