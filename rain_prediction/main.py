# rain_prediction/main.py

from fastapi import FastAPI
import uvicorn

# Import your custom modules
from rain_prediction.modeling import predict
from rain_prediction.schemas.rain_schema import RainPredictionInput

app = FastAPI(
    title="Rain Prediction API",
    description="An API to predict whether it will rain tomorrow based on weather data.",
    version="1.0.0"
)

# Load the model once when the application starts up.
# This is efficient because we don't reload the model on every request.
pipeline = predict.load_model()

@app.get("/")
def read_root():
    """A simple endpoint to check if the API is running."""
    return {"status": "✅", "message": "Welcome to the Rain Prediction API!"}

@app.post("/predict")
def predict_rain(data: RainPredictionInput):
    """Makes a prediction on whether it will rain tomorrow."""
    
    # Convert the Pydantic input object to a dictionary
    input_data = data.dict()
    
    # Pass the loaded pipeline and the input data to the prediction function
    prediction_result = predict.make_prediction(pipeline=pipeline, input_data=input_data)
    
    return prediction_result

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)