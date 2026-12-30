# Used Car Price Predictor App

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Library-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458.svg)
![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-013243.svg)
![Machine Learning](https://img.shields.io/badge/Focus-Machine%20Learning-red.svg)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen.svg)

A **Streamlit web app** that predicts the price of a used car from its main properties. The app loads a pre-trained **Scikit-learn** model, takes car details from the user, and shows the estimated price in several currencies.

This project is the deployment step of my earlier machine learning project: [used_cars_ml](https://github.com/compuser21/used_cars_ml), where the model was trained, compared, and tuned.

---

## Project Overview

The app turns a trained regression model into a simple, interactive tool. Instead of running a notebook, anyone can enter a car's details and get a price estimate in seconds.

**Goal:** Let the user enter a car's features and instantly see its predicted market price.

---

## Features

- Simple two-column interface built with Streamlit
- Input form for the main car properties
- Instant price prediction with one click
- Price shown in **CNY**, **USD**, **AZN**, and **INR**
- Summary cards of the selected car next to the result

---

## Input Features

| Feature | Input type | Values |
| ------- | ---------- | ------ |
| Car Brand | Dropdown | Maruti, Hyundai, Honda, Tata, Renault, KIA, Mahindra, Ford, Volkswagen, Nissan, MG, Toyota, Datsun, Skoda, Jeep |
| Manufacturing Year | Slider | 2010 – 2026 |
| Km driven | Number input | 0 – 500,000 |
| Engine Capacity (CC) | Number input | 500 – 3000 |
| Transmission | Dropdown | Manual / Automatic |
| Ownership | Dropdown | 1st / 2nd / 3rd owner |

---

## How It Works

```
User input (Streamlit form)
        ↓
Feature preprocessing (prediction.py)
  - Encode categorical features (brand, transmission, ownership)
  - Create new features (e.g. age of the car)
        ↓
Pre-trained model (models/)
        ↓
Predicted price in INR
        ↓
Currency conversion (INR → CNY / USD / AZN)
        ↓
Result shown in the app
```

The model was trained on the Kaggle dataset [Cars India Pre-Owned](https://www.kaggle.com/datasets/mrmars1010/cars-india-pre-owned), so the raw prediction is in **Indian Rupees (INR)**.

---

## Currency Conversion

The model predicts the price in INR. The app then converts it using fixed rates written in `main.py`:

| Currency | Rate (1 INR =) |
| -------- | -------------- |
| CNY 🇨🇳 | 0.0726 |
| USD 🇺🇸 | 0.0109 |
| AZN 🇦🇿 | 0.0185 |

> These rates are hard-coded and do not update automatically. Change them in `main.py` if you need current values.

---

## Project Structure

```
used_cars_predictor/
│
├── .streamlit/          # Streamlit configuration
├── models/              # Saved pre-trained model files
├── cars.csv             # Cleaned dataset
├── main.py              # Streamlit app (user interface)
├── prediction.py        # Preprocessing + prediction logic
├── requirements.txt     # Python dependencies
└── README.md
```

---

## Requirements

Main libraries used:

- streamlit

- pandas

- numpy

- scikit-learn

- joblib

Install them with:

```
pip install -r requirements.txt
```

---

## How to Run

Clone the repository:

```
git clone https://github.com/compuser21/used_cars_predictor.git
cd used_cars_predictor
```

Install dependencies:

```
pip install -r requirements.txt
```

Start the app:

```
streamlit run main.py
```

Then open the local URL shown in the terminal (usually `http://localhost:8501`).

---

## Usage

1. Choose the **car brand**.
2. Set the **manufacturing year** with the slider.
3. Enter **km driven** and **engine capacity**.
4. Select **transmission** and **ownership**.
5. Click **🔍 Predict**.
6. Read the estimated price in the **Prediction result** column.

---

## Limitations

- The model only knows the 15 brands in the dropdown and the ranges listed above.
- Training data comes from the Indian used car market, so prices for other markets are only rough conversions.
- Features such as fuel type, car condition, accident history, and city are not used.
- Currency rates are fixed, not live.
- The result is an **estimate**, not an official valuation.

---

## Key Learnings

- Moved a trained ML model from a notebook into a working web app.

- Kept preprocessing in the app identical to the training pipeline.

- Built an interactive UI with Streamlit columns, containers, and widgets.

- Separated the interface (`main.py`) from the prediction logic (`prediction.py`).

---

## Future Improvements

- Deploy the app online (Streamlit Community Cloud).

- Use live exchange rates from an API.

- Add more input features (fuel type, insurance, service history).

- Upgrade to a stronger model (tuned Gradient Boosting, XGBoost / LightGBM).

- Show a price range instead of a single number.

---

## Related Project

- [used_cars_ml](https://github.com/compuser21/used_cars_ml): model training, comparison, tuning, and evaluation.

---

## Author

- Li Zhao (compuser21)
- Aspiring Data Analyst / ML Engineer
- Focus: Data Analysis, Machine Learning, and Real-world Data Projects
- [GitHub: @compuser21](https://github.com/compuser21)
