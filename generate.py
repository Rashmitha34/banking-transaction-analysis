import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

rows = []
for month in range(1, 13):
    start = pd.Timestamp(2025, month, 1)
    rows.extend([(start, "Salary", 320000), (start, "Rent", -130000)])
    for _ in range(rng.integers(35, 61)):
        date = start + pd.Timedelta(days=int(rng.integers(start.days_in_month)))
        rows.append((date, rng.choice(["Food", "Transport", "Shopping"]), -rng.integers(500, 7500)))
pd.DataFrame(rows, columns=["date", "category", "cents"]).sort_values("date").to_csv("transactions.csv", index=False)
