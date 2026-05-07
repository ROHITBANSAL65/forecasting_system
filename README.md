# Enterprise Sales Forecasting System

## Overview

This project is a production-grade end-to-end time series forecasting system designed to predict the next 8 weeks of sales for each state using historical sales data.

The system follows real-world machine learning engineering and backend development practices by integrating:

- Multiple forecasting algorithms
- Automated model comparison and selection
- Advanced feature engineering
- REST API deployment
- Modular architecture
- Dockerized deployment

The objective of this project is to simulate how forecasting systems are designed and deployed in enterprise environments.

---

# Problem Statement

Forecast the next 8 weeks of sales for each state using historical sales records.

The system must:

- Handle missing dates and missing values
- Detect and learn seasonality and trends
- Train multiple forecasting models
- Automatically select the best-performing model
- Serve predictions through REST APIs
- Follow production-level software engineering standards

---

# Key Features

## Forecasting Models

The system trains and compares the following forecasting algorithms:

1. SARIMA
2. Facebook Prophet
3. XGBoost with lag features
4. LSTM Deep Learning Model

---

## Feature Engineering

Advanced time series feature engineering includes:

- Lag Features
  - t-1
  - t-7
  - t-30

- Rolling Statistics
  - Rolling mean
  - Rolling standard deviation

- Date-Based Features
  - Day of week
  - Month
  - Week of year

- Holiday Features
  - Indian holiday flag generation

---

## Automated Model Selection

All models are evaluated using validation metrics:

- RMSE
- MAE
- MAPE

The system automatically selects the best-performing model for each state.

---

## REST API

Predictions are exposed through FastAPI endpoints.

### Available APIs

| Endpoint | Method | Description |
|---|---|---|
| `/forecast` | POST | Generate forecasts |
| `/metrics/{state}` | GET | Retrieve model metrics |
| `/health` | GET | API health check |
| `/retrain` | POST | Retrain models |

Swagger documentation is automatically available at:

```text
/docs
```

---

# Project Architecture

```text
forecasting-system/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── data/
│   ├── features/
│   ├── models/
│   ├── pipelines/
│   ├── services/
│   ├── utils/
│   └── main.py
│
├── notebooks/
├── tests/
├── saved_models/
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

# Technology Stack

| Category | Technology |
|---|---|
| Backend Framework | FastAPI |
| Statistical Forecasting | Statsmodels |
| Machine Learning | XGBoost |
| Deep Learning | TensorFlow / Keras |
| Forecasting Library | Prophet |
| Data Processing | Pandas, NumPy |
| Experiment Tracking | MLflow |
| Containerization | Docker |
| Validation | Pydantic |
| Visualization | Plotly, Matplotlib |

---

# Data Processing Pipeline

## Step 1: Data Ingestion

- Load Excel dataset
- Parse date columns
- Sort records by state and date

---

## Step 2: Missing Data Handling

- Generate continuous date ranges
- Handle missing timestamps
- Interpolate missing sales values

---

## Step 3: Feature Engineering

Generate forecasting features including:

- Lag variables
- Rolling window statistics
- Seasonal indicators
- Holiday indicators

---

## Step 4: Time Series Validation

The system uses chronological train-validation splits to prevent data leakage.

Example:

```python
train = df[:-56]
validation = df[-56:]
```

---

## Step 5: Model Training

Each forecasting model is trained independently on historical sales data.

---

## Step 6: Model Evaluation

Models are compared using:

- RMSE
- MAE
- MAPE

The best-performing model is automatically selected.

---

## Step 7: Forecast Generation

The selected model generates 8-week forecasts for each state.

---

# Model Details

## SARIMA

Used for:
- Trend modeling
- Seasonal decomposition
- Statistical forecasting

---

## Prophet

Used for:
- Business seasonality
- Holiday effects
- Trend forecasting

---

## XGBoost

Used for:
- Feature-based forecasting
- Complex nonlinear patterns
- High-performance regression

---

## LSTM

Used for:
- Sequential learning
- Deep temporal dependencies
- Neural forecasting

---

# Installation

## Clone Repository

```bash
git clone <repository-url>
cd forecasting-system
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Application

## Start FastAPI Server

```bash
uvicorn app.main:app --reload
```

Server runs at:

```text
http://localhost:8000
```

Swagger API documentation:

```text
http://localhost:8000/docs
```

---

# Docker Deployment

## Build Docker Image

```bash
docker build -t forecasting-api .
```

## Run Docker Container

```bash
docker run -p 8000:8000 forecasting-api
```

---

# Example API Request

## Forecast Endpoint

### Request

```json
{
  "state": "Punjab",
  "weeks": 8
}
```

### Response

```json
{
  "state": "Punjab",
  "model_used": "XGBoost",
  "forecast": [
    {
      "date": "2026-06-01",
      "sales": 15230
    }
  ]
}
```

---

# Model Evaluation Metrics

| Metric | Purpose |
|---|---|
| RMSE | Penalizes large prediction errors |
| MAE | Measures average forecast error |
| MAPE | Business-friendly percentage error |

---

# Logging and Monitoring

The system supports:

- Centralized logging
- Error handling
- API monitoring
- Model tracking
- MLflow experiment logging

---

# Production Features

- Modular architecture
- RESTful APIs
- Dockerized deployment
- Validation pipelines
- Automated model selection
- Scalable design
- Production-ready structure

---

# Future Improvements

Potential enhancements include:

- Hyperparameter tuning with Optuna
- Ensemble forecasting
- CI/CD pipeline integration
- Cloud deployment
- Drift detection
- Redis caching
- PostgreSQL integration

---

# Conclusion

This project demonstrates the complete lifecycle of building a production-grade forecasting platform using machine learning, deep learning, statistical forecasting, and backend engineering practices.

The system is designed to reflect enterprise-level standards in:
- Machine Learning Engineering
- Time Series Forecasting
- API Development
- MLOps
- Production Deployment
