import pandas as pd
import random
import os

os.makedirs("data/raw", exist_ok=True)

rows = []

for _ in range(500):  # SAFE
    distance = random.uniform(2, 8)
    payload = random.uniform(0.5, 2)
    wind = random.uniform(0, 6)
    battery = random.uniform(75, 100)
    delivery_time = distance * (1 + wind / 15)

    rows.append([distance, payload, wind, battery, delivery_time, 1])

for _ in range(500):  # UNSAFE
    distance = random.uniform(9, 15)
    payload = random.uniform(3, 5)
    wind = random.uniform(12, 20)
    battery = random.uniform(30, 50)
    delivery_time = distance * (1 + wind / 15)

    rows.append([distance, payload, wind, battery, delivery_time, 0])

df = pd.DataFrame(rows, columns=[
    "distance", "payload", "wind", "battery",
    "delivery_time", "success"
])

df.to_csv("data/raw/drone_data.csv", index=False)
print("✅ Balanced dataset generated (1000 rows)")
