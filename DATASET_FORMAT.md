# Dataset format required for the example model

Create a CSV file named `crop_yield_data.csv` with verified historical records.
Use one row per field/crop/season observation.

Required columns:
- `crop` (text, e.g. Rice)
- `soil_type` (text, e.g. Clay)
- `season` (text, e.g. Kharif)
- `area_hectares` (number)
- `soil_ph` (number)
- `rainfall_mm` (number)
- `temperature_c` (number)
- `humidity_percent` (number)
- `fertilizer_kg_per_hectare` (number)
- `previous_yield_t_per_hectare` (number)
- `yield_t_per_hectare` (target value from verified records)

Do not invent training records or use the illustrative values in the report as
real training data. Prediction quality depends on dataset quality and local relevance.
