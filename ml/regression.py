# Testing regression model for delivery time

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import joblib

df = pd.read_csv("data/processed/cleaned_data.csv")

X = df[["distance", "payload", "wind"]]
y = df["delivery_time"]

X_train, X_test, y_train, y_test = train_test_split(X, y)

model = LinearRegression()
model.fit(X_train, y_train)

joblib.dump(model, "models/regression_model.pkl")
