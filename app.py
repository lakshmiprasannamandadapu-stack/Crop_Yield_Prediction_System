from flask import Flask, request, jsonify
from pathlib import Path
import joblib
import pandas as pd

app = Flask(__name__)
MODEL_PATH = Path("crop_yield_model.joblib")

# Train the model first using train_model.py.
model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None

REQUIRED_FIELDS = [
    "crop", "soil_type", "season", "area_hectares", "soil_ph",
    "rainfall_mm", "temperature_c", "humidity_percent",
    "fertilizer_kg_per_hectare", "previous_yield_t_per_hectare"
]

@app.get("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "model_loaded": model is not None,
        "message": "Crop Yield Prediction API"
    })

@app.post("/api/predict")
def predict_yield():
    if model is None:
        return jsonify({
            "error": "Model file not found. Run train_model.py first."
        }), 503

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400

    missing = [field for field in REQUIRED_FIELDS if field not in data]
    if missing:
        return jsonify({
            "error": "Required fields are missing.",
            "missing_fields": missing
        }), 400

    try:
        numeric_fields = [
            "area_hectares", "soil_ph", "rainfall_mm", "temperature_c",
            "humidity_percent", "fertilizer_kg_per_hectare",
            "previous_yield_t_per_hectare"
        ]
        row = dict(data)
        for field in numeric_fields:
            row[field] = float(row[field])

        if row["area_hectares"] <= 0:
            return jsonify({"error": "area_hectares must be greater than zero."}), 400

        features = pd.DataFrame([row], columns=REQUIRED_FIELDS)
        yield_per_hectare = float(model.predict(features)[0])
        total_production = yield_per_hectare * row["area_hectares"]

        return jsonify({
            "predicted_yield_t_per_hectare": round(yield_per_hectare, 3),
            "estimated_total_production_tonnes": round(total_production, 3),
            "unit": "tonnes",
            "notice": "Estimate only; validate with local agricultural conditions."
        })
    except (TypeError, ValueError):
        return jsonify({"error": "Numeric fields must contain valid numbers."}), 400

if __name__ == "__main__":
    app.run(debug=True)
