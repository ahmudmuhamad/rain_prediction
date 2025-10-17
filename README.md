-----

# Rain Prediction 🌦️

[](https://opensource.org/licenses/MIT)
[](https://www.python.org/downloads/)
[](https://fastapi.tiangolo.com/)

A machine learning project designed to predict whether it will rain tomorrow based on historical weather data. Built using the **Cookiecutter Data Science** template for reproducibility and modularity.

-----

## ✨ Features

  * **End-to-end ML pipeline**: From data ingestion and feature engineering to model training and prediction.
  * **REST API**: Real-time rain prediction served via a FastAPI-based API with interactive Swagger UI documentation (`/docs`).
  * **Modular Codebase**: Organized structure for easy extension and maintenance.
  * **EDA Notebooks**: Jupyter notebooks for exploratory data analysis (EDA) and visualization.
  * **Docker Support**: Includes a `Dockerfile` for building and running in a reproducible containerized environment.
  * **Comprehensive Tooling**: Includes logging, configuration management, and a `Makefile` for automation.

-----

## 🚀 API Endpoints

### Health Check

Returns the API status and a welcome message.

  * **Endpoint**: `GET /`
  * **Example Response**:
    ```json
    {
      "status": "✅",
      "message": "Welcome to the Rain Prediction API!"
    }
    ```

### Predict Rain

Accepts weather data and returns a prediction ("Yes" or "No") along with the predicted probability.

  * **Endpoint**: `POST /predict`
  * **Request Body (JSON)**:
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
  * **Success Response**:
    ```json
    {
        "prediction": "No",
        "probability_of_rain": 0.1234
    }
    ```
  * **Error Responses**:
    ```json
    {
      "error": "Missing required field: <field_name>"
    }
    ```
    ```json
    {
      "error": "Invalid value for field: <field_name>. Expected range: [min, max]"
    }
    ```

-----

## 📋 Input Schema

The `/predict` endpoint expects a JSON payload with the following fields:

| Field Name      | Type    | Description                       |
| --------------- | ------- | --------------------------------- |
| `Location`      | `str`   | City or region name               |
| `MinTemp`       | `float` | Minimum temperature (°C)          |
| `MaxTemp`       | `float` | Maximum temperature (°C)          |
| `Rainfall`      | `float` | Rainfall amount (mm)              |
| `Evaporation`   | `float` | Evaporation amount (mm)           |
| `Sunshine`      | `float` | Sunshine duration (hours)         |
| `WindGustDir`   | `str`   | Direction of wind gust            |
| `WindGustSpeed` | `float` | Speed of wind gust (km/h)         |
| `WindDir9am`    | `str`   | Wind direction at 9 AM            |
| `WindDir3pm`    | `str`   | Wind direction at 3 PM            |
| `WindSpeed9am`  | `float` | Wind speed at 9 AM (km/h)         |
| `WindSpeed3pm`  | `float` | Wind speed at 3 PM (km/h)         |
| `Humidity9am`   | `float` | Humidity at 9 AM (%)              |
| `Humidity3pm`   | `float` | Humidity at 3 PM (%)              |
| `Pressure9am`   | `float` | Atmospheric pressure at 9 AM      |
| `Pressure3pm`   | `float` | Atmospheric pressure at 3 PM      |
| `Cloud9am`      | `float` | Cloud cover at 9 AM (oktas)       |
| `Cloud3pm`      | `float` | Cloud cover at 3 PM (oktas)       |
| `Temp9am`       | `float` | Temperature at 9 AM (°C)          |
| `Temp3pm`       | `float` | Temperature at 3 PM (°C)          |
| `RainToday`     | `str`   | Did it rain today? ("Yes"/"No")   |
| `year`          | `int`   | Year of the observation           |
| `month`         | `int`   | Month of the observation          |

-----

## 🤖 Model Details

  * **Model**: Logistic Regression pipeline (`scikit-learn`).
  * **Rationale**: Chosen for its simplicity, speed, and high interpretability.
  * **Performance**:
      * **Accuracy**: 85%
      * **Precision**: 80%
      * **Recall**: 78%
  * **Location**: The trained model artifact is saved at `models/logistic_regression_pipeline.pkl`.
  * **Input Features**: As listed in the **Input Schema** section.
  * **Output**: Probability and a binary prediction ("Yes"/"No").

-----

## 📂 Project Structure

```
├── rain_prediction/      # Source code
│   ├── config.py         # Configuration and paths
│   ├── dataset.py        # Data loading/generation
│   ├── features.py       # Feature engineering
│   ├── modeling/         # Model training and prediction
│   │   ├── train.py      # Model training
│   │   └── predict.py    # Model inference
│   ├── plots.py          # Visualization
│   └── schemas/          # Input schema definitions
├── notebooks/            # Jupyter notebooks for EDA and modeling
├── models/               # Trained model artifacts
├── data/                 # Data folders (raw, processed, etc.)
├── reports/              # Generated reports and figures
├── logs/                 # Application logs
├── requirements.txt      # Python dependencies
├── Dockerfile            # Docker support
└── Makefile              # Automation commands
```

-----

## 🔧 Installation & Setup

### 1\. Clone the Repository

```bash
git clone https://github.com/yourusername/rain_prediction.git
cd rain_prediction
```

### 2\. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3\. (Optional) Set Up Environment Variables

Create a `.env` file in the root directory for custom configuration (see `rain_prediction/config.py`).

### 4\. Train the Model

If a pre-trained model isn't available, run the training script:

```bash
python rain_prediction/modeling/train.py
```

The trained model will be saved to `models/logistic_regression_pipeline.pkl`.

### 5\. Run the API Server

```bash
uvicorn rain_prediction.main:app --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`.

-----

## 📖 Usage Guide

### Test the API

  * **Health check**:
    ```bash
    curl http://localhost:8000/
    ```
  * **Prediction**:
    ```bash
    curl -X POST "http://localhost:8000/predict" \
    -H "Content-Type: application/json" \
    -d '{"Location": "Sydney", "MinTemp": 12.3, ...}'
    ```

### Explore Data & Notebooks

The `notebooks/` directory contains detailed steps for exploratory analysis and model building.

### Visualizations

Generated figures are stored in `reports/figures/`. Examples include:

  * Correlation heatmap of weather features.
  * Feature importance plot for the logistic regression model.

-----

## 🧪 Testing and Debugging

  * **Run unit tests**:
    ```bash
    make test
    ```
  * **Debugging**:
    Logs are stored in `logs/app.log`. You can monitor them in real-time:
    ```bash
    tail -f logs/app.log
    ```

-----

## 🐳 Dockerized Deployment

You can run the Rain Prediction API using Docker for a fully containerized and reproducible environment.

### 1\. Build the Docker Image

```bash
docker build -t rain-prediction-api .
```

### 2\. Run the Container

```bash
docker run -p 8000:8000 rain-prediction-api
```

The API will be available at `http://localhost:8000`.

-----

## 🤝 Development & Contribution

1.  Fork the repository and create a new branch for your changes.
2.  Follow the **PEP 8** style guide.
3.  Write unit tests for new features.
4.  Submit a pull request with a detailed description of your changes.

-----

## 🙏 Acknowledgements

  * [Cookiecutter Data Science](https://github.com/drivendata/cookiecutter-data-science)
  * [scikit-learn](https://scikit-learn.org/)
  * [FastAPI](https://fastapi.tiangolo.com/)
  * [Loguru](https://github.com/Delgan/loguru)
  * [Pandas](https://pandas.pydata.org/)

-----

## 📜 License

This project is licensed under the **MIT License**. See the `LICENSE` file for details.
