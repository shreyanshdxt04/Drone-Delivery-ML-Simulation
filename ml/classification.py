# Bugfix: improved unsafe prediction handling

import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("data/processed/cleaned_data.csv")

X = df[["distance", "payload", "wind", "battery"]]
y = df["success"]

model = RandomForestClassifier(
    n_estimators=200,
    max_depth=8,
    class_weight={0: 2, 1: 1},  # Penalize unsafe errors
    random_state=42
)

model.fit(X, y)

joblib.dump(model, "models/classification_model.pkl")
print("✅ RandomForest trained & saved")
