"""
Example training script.

Prepare crop_yield_data.csv with the columns listed in DATASET_FORMAT.md.
The target column must contain verified historical yield values.
"""
import pandas as pd
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import mean_absolute_error, r2_score

DATA_FILE = "crop_yield_data.csv"
MODEL_FILE = "crop_yield_model.joblib"
TARGET = "yield_t_per_hectare"

categorical = ["crop", "soil_type", "season"]
numeric = [
    "area_hectares", "soil_ph", "rainfall_mm", "temperature_c",
    "humidity_percent", "fertilizer_kg_per_hectare",
    "previous_yield_t_per_hectare"
]
features = categorical + numeric

data = pd.read_csv(DATA_FILE)
required = features + [TARGET]
missing = [column for column in required if column not in data.columns]
if missing:
    raise ValueError(f"CSV is missing columns: {missing}")

X = data[features]
y = data[TARGET]

preprocess = ColumnTransformer([
    ("categorical", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore"))
    ]), categorical),
    ("numeric", SimpleImputer(strategy="median"), numeric)
])

pipeline = Pipeline([
    ("preprocess", preprocess),
    ("regressor", RandomForestRegressor(
        n_estimators=200, random_state=42
    ))
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
pipeline.fit(X_train, y_train)
predictions = pipeline.predict(X_test)

print("MAE:", round(mean_absolute_error(y_test, predictions), 3))
print("R2:", round(r2_score(y_test, predictions), 3))

joblib.dump(pipeline, MODEL_FILE)
print(f"Saved model to {MODEL_FILE}")
