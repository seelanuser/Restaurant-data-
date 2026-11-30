"""Creates a SAMPLE Zomato-style dataset so the project runs offline.
Replace data/zomato.csv with the real Kaggle file (map column names in schema.sql)."""
import numpy as np, pandas as pd
rng = np.random.default_rng(11)
n = 1500
cities = ["Chennai","Bengaluru","Mumbai","Delhi","Hyderabad","Kolkata","Pune","Madurai"]
cuis = ["North Indian","South Indian","Chinese","Biryani","Fast Food","Cafe","Italian","Desserts"]
city = rng.choice(cities, n, p=[.16,.2,.17,.17,.11,.07,.07,.05])
cuisine = rng.choice(cuis, n)
cost = (rng.gamma(4, 120, n).round(-1) + 100).astype(int)
rating = np.clip(np.round(3.0 + cost/1500 + rng.normal(0.45, 0.4, n), 1), 1.5, 5.0)
df = pd.DataFrame({"restaurant_id": range(1, n+1), "name": [f"Restaurant {i}" for i in range(1, n+1)], "city": city,
    "cuisine": cuisine, "cost_for_two": cost, "rating": rating, "votes": rng.integers(5, 3000, n),
    "online_delivery": rng.choice(["Yes","No"], n, p=[.6,.4])})
df.loc[rng.choice(n, 40, replace=False), "rating"] = np.nan
df = pd.concat([df, df.sample(15, random_state=2)])
df.to_csv("data/zomato.csv", index=False)
print("Saved data/zomato.csv", df.shape)
