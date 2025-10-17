# Rain Prediction

<a target="_blank" href="https://cookiecutter-data-science.drivendata.org/">
    <img src="https://img.shields.io/badge/CCDS-Project%20template-328F97?logo=cookiecutter" />
</a>

## Overview
Rain Prediction is a machine learning project designed to predict whether it will rain tomorrow based on weather data. It provides a FastAPI-based RESTful API for model inference, as well as scripts and notebooks for data exploration, feature engineering, and model training.

## Features
- End-to-end ML pipeline: data ingestion, feature engineering, model training, and prediction
- REST API for real-time rain prediction
- Modular codebase for easy extension
- Jupyter notebooks for exploratory data analysis
- Docker support for reproducible environments
- Logging and configuration management

## API Endpoints
### 1. Health Check
- **GET /**
  - Returns API status and welcome message.
  - Example response:
    ```json
    {"status": "✅", "message": "Welcome to the Rain Prediction API!"}
    ```

### 2. Predict Rain
- **POST /predict**
  - Accepts weather data and returns prediction ("Yes" or "No") and probability.
  - Request body (JSON):
    ```json
    {
      "Location": "Sydney",
      "MinTemp": 12.3,
      "MaxTemp": 22.1,
      "Rainfall": 0.0,
      "Evaporation": 4.5,
      "Sunshine": 8.2,
      "WindGustDir": "N",
      "WindGustSpeed": 35.0,
      "WindDir9am": "NW",
      "WindDir3pm": "SE",
      "WindSpeed9am": 15.0,
      "WindSpeed3pm": 20.0,
      "Humidity9am": 68.0,
      "Humidity3pm": 55.0,
      "Pressure9am": 1012.0,
      "Pressure3pm": 1010.0,
      "Cloud9am": 3.0,
      "Cloud3pm": 2.0,
      "Temp9am": 16.0,
      "Temp3pm": 21.0,
      "RainToday": "No",
      "year": 2024,
      "month": 6
    }
    ```
  - Response:
    ```json
    {
      "prediction": "No",
      "probability_of_rain": 0.1234
    }
    ```

## Input Schema
The API expects the following fields (see `rain_prediction/schemas/rain_schema.py`):
- Location: str
- MinTemp: float
- MaxTemp: float
- Rainfall: float
- Evaporation: float
- Sunshine: float
- WindGustDir: str
- WindGustSpeed: float
- WindDir9am: str
- WindDir3pm: str
- WindSpeed9am: float
- WindSpeed3pm: float
- Humidity9am: float
- Humidity3pm: float
- Pressure9am: float
- Pressure3pm: float
- Cloud9am: float
- Cloud3pm: float
- Temp9am: float
- Temp3pm: float
- RainToday: str
- year: int
- month: int

## Model Details
- Model: Logistic Regression pipeline (scikit-learn)
- Location: `models/logistic_regression_pipeline.pkl`
- Input features: As listed above
- Output: Probability and binary prediction ("Yes"/"No")

## Project Structure
```
├── rain_prediction/         # Source code
│   ├── config.py            # Configuration and paths
│   ├── dataset.py           # Data loading/generation
│   ├── features.py          # Feature engineering
│   ├── modeling/            # Model training and prediction
│   │   ├── train.py         # Model training
│   │   └── predict.py       # Model inference
│   ├── plots.py             # Visualization
│   └── schemas/             # Input schema definitions
├── notebooks/               # Jupyter notebooks for EDA and modeling
├── models/                  # Trained model artifacts
├── data/                    # Data folders (raw, processed, etc.)
├── reports/                 # Generated reports and figures
├── requirements.txt         # Python dependencies
├── Dockerfile               # Docker support
├── Makefile                 # Automation commands
```

## Installation & Setup
### 1. Clone the repository
```bash
git clone https://github.com/yourusername/rain_prediction.git
cd rain_prediction
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. (Optional) Set up environment variables
- Create a `.env` file in the root directory for custom configuration (see `rain_prediction/config.py`).

### 4. Train the model (if not already trained)
- Run the training script or use the provided notebook:
```bash
python rain_prediction/modeling/train.py
```
- The trained model will be saved to `models/logistic_regression_pipeline.pkl`.

### 5. Run the API server
```bash
uvicorn rain_prediction.main:app --host 0.0.0.0 --port 8000
```
- The API will be available at [http://localhost:8000](http://localhost:8000)

## Usage Guide
### 1. Test the API
- Health check:
  ```bash
  curl http://localhost:8000/
  ```
- Prediction:
  ```bash
  curl -X POST "http://localhost:8000/predict" -H "Content-Type: application/json" -d '{"Location": "Sydney", "MinTemp": 12.3, ...}'
  ```

### 2. Explore Data & Notebooks
- See `notebooks/` for exploratory analysis and model building steps.

### 3. Visualizations
- Generated figures are in `reports/figures/`.

## Development & Contribution
- Follow standard Python best practices
- Use `Makefile` for automation (e.g., `make train`, `make test`)
- Run tests in `tests/`
- Documentation in `docs/`

## License
See [LICENSE](LICENSE) for details.

## Acknowledgements
- [Cookiecutter Data Science](https://cookiecutter-data-science.drivendata.org/)
- [scikit-learn](https://scikit-learn.org/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Loguru](https://github.com/Delgan/loguru)
- [Pandas](https://pandas.pydata.org/)

## Dockerized Deployment

You can run the Rain Prediction API using Docker for a fully containerized and reproducible environment.

### 1. Build the Docker Image
```bash
docker build -t rain-prediction-api .
```

        