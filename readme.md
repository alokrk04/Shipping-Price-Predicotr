# Shipping Cost Estimator 🚢📦

A beginner-friendly machine learning project that predicts shipping costs based on package dimensions, weight, distance, and shipping speed. Built with Python, scikit-learn, and designed for easy use via the terminal.

---

## Features

- Predicts shipping cost using a trained Random Forest regression model
- Accepts real-time user input with helpful input validation and colorful terminal output (powered by `colorama`)
- Handles volumetric weight and chargeable weight calculations automatically
- Generates a prediction vs actual cost graph (see `prediction_vs_actual.png`)
- Lightweight and easy to extend or retrain with your own data

---

## Demo

![Shipping Cost Estimator Demo](image.png)

---

## Actual Price vs Predicted Price

![Graph of Performance](prediction_vs_actual.png)

## Installation

1. Clone this repo:

```bash
git clone https://github.com/captainaraf/Shipping-Cost-Predictor.git
cd Shipping-Cost-Predictor
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # On Windows use: venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Before running the estimator, you can train model file `random_forest_model.pkl` in the project directory. You can train and save the model using the Jupyter notebook included in the repo.
The model that I trained is also includded with the repo, so you can use this too.
Run the estimator:

```bash
python main.py
```
# Shipping-Price-Predicotr
# Shipping-Price-Predicotr
