from pathlib import Path
import joblib
import pandas as pd
from sklearn.preprocessing import StandardScaler

#pathes for files
BASE_PATH = Path(__file__).resolve().parent
MODEL_PATH = BASE_PATH / 'models' / 'model.pkl'

FEATURES = ['brand', 'transmission', 'make_year', 'engine_capacity(CC)', 'ownership', 'km_driven']
CATEGORICAL = ['brand', 'transmission', 'ownership']

def build_scaler():
    #scaling values in order to get correct predictions
    df = pd.read_csv(BASE_PATH / 'cars.csv')
    X = pd.get_dummies(df[FEATURES], columns=CATEGORICAL, drop_first=False, dtype=int)
    return StandardScaler().fit(X)

model = joblib.load(MODEL_PATH)
scaler = build_scaler()

def predict(car_brand, year, km_driven, engine_capacity, transmission, ownership):
    row = pd.DataFrame([{
        'brand': car_brand,
        'transmission': transmission,
        'make_year': year,
        'engine_capacity(CC)': engine_capacity,
        'ownership': ownership,
        'km_driven': km_driven,
    }])
    #converting categorical features to numbers
    row = pd.get_dummies(row, columns=CATEGORICAL, dtype=int)
    row = row.reindex(columns=scaler.feature_names_in_, fill_value=0)

    return model.predict(scaler.transform(row))[0]
