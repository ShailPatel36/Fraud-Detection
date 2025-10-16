from prediction_Validation_Insertion import pred_validation
from predictFromModel import prediction

if __name__ == "__main__":
    path = 'Prediction_Batch_files'
    pred_val = pred_validation(path)
    pred_val.prediction_validation()
    pred = prediction(path)
    result_path = pred.predictionFromModel()
    print(f"Prediction File created at {result_path}")
