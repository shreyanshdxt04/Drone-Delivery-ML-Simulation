import pandas as pd
import os

os.makedirs("data/processed", exist_ok=True)

df = pd.read_csv("data/raw/drone_data.csv")
df.to_csv("data/processed/cleaned_data.csv", index=False)

print("✅ Data preprocessing complete (no scaling)")
