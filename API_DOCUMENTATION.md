# Crop Yield Prediction API (starter API design)

This folder contains a sample Flask REST API aligned with the project report.
It is a starter implementation, not proof that a production API or trained model
has already been deployed.

## Base URL (local)
`http://127.0.0.1:5000`

## 1. Health check
- Method: `GET`
- Path: `/api/health`
- Purpose: Check whether the API is running and whether a trained model is loaded.

Example response:
```json
{
  "status": "ok",
  "model_loaded": true,
  "message": "Crop Yield Prediction API"
}
```

## 2. Predict crop yield
- Method: `POST`
- Path: `/api/predict`
- Content-Type: `application/json`
- Purpose: Submit crop, soil, weather and historical information and receive an
  estimated yield.

Example request:
```json
{
  "crop": "Rice",
  "soil_type": "Clay",
  "season": "Kharif",
  "area_hectares": 2.0,
  "soil_ph": 6.4,
  "rainfall_mm": 820,
  "temperature_c": 27,
  "humidity_percent": 70,
  "fertilizer_kg_per_hectare": 100,
  "previous_yield_t_per_hectare": 4.0
}
```

Example response (illustrative only; actual values depend on the trained model):
```json
{
  "predicted_yield_t_per_hectare": 4.5,
  "estimated_total_production_tonnes": 9.0,
  "unit": "tonnes",
  "notice": "Estimate only; validate with local agricultural conditions."
}
```

## Error responses
- `400`: Invalid JSON, missing fields, or invalid numeric values.
- `503`: The trained model file has not been created yet.

## Run locally
1. Install packages: `pip install -r requirements.txt`
2. Prepare `crop_yield_data.csv` using `DATASET_FORMAT.md`.
3. Train the model: `python train_model.py`
4. Start the API: `python app.py`
5. Test `GET /api/health` and `POST /api/predict` using Postman.

## Weather data
The project report describes a Weather API or verified local weather records as a
weather-data source. No specific provider, API key, or live weather integration
is included here. Add the provider selected by your team and keep API keys out of
GitHub (use environment variables).
