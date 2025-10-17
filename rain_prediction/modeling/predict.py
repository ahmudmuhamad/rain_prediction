# rain_prediction/modeling/predict.py

import pickle
import pandas as pd
from loguru import logger

# Import the config file that holds the model path
from rain_prediction import config

def load_model():
    """Loads the trained pipeline from the path specified in the config."""
    try:
        with open(config.MODELS_DIR / "logistic_regression_pipeline.pkl", 'rb') as f:
            pipeline = pickle.load(f)
        logger.info("✅ Model pipeline loaded successfully.")
        return pipeline
    except FileNotFoundError:
        logger.error(f"❌ Error: Model file not found at {config.MODELS_DIR}")
        return None
    except Exception as e:
        logger.error(f"❌ An error occurred while loading the model: {e}")
        return None

def make_prediction(pipeline, input_data):
    """
    Makes a prediction using the loaded model pipeline.

    Args:
        pipeline: The loaded scikit-learn pipeline object.
        input_data (dict): The input data for a single prediction.
    
    Returns:
        A dictionary containing the prediction and probability.
    """
    if pipeline is None:
        return {"error": "Prediction failed: Model is not available."}
        
    try:
        # Convert the input dictionary to a pandas DataFrame
        input_df = pd.DataFrame([input_data])
        
        # Ensure data types are correct (especially for categorical features)
        input_df = input_df.astype({
            'Location': str, 'WindGustDir': str, 'WindDir9am': str, 
            'WindDir3pm': str, 'RainToday': str
        })
        
        # Get prediction (0 or 1) and the probability for class 1 ('Yes')
        prediction_raw = pipeline.predict(input_df)[0]
        probability = pipeline.predict_proba(input_df)[0][1]
        
        # Convert numerical prediction to a human-readable label
        prediction_label = "Yes" if prediction_raw == 1 else "No"
        
        return {
            "prediction": prediction_label,
            "probability_of_rain": float(f"{probability:.4f}")
        }
    except Exception as e:
        logger.error(f"❌ An error occurred during prediction: {e}")
        return {"error": "An error occurred during prediction. Check input data."}