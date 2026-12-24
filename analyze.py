import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                     "axes.titleweight": "bold", "axes.titlepad": 14})
fig, ax = plt.subplots(figsize=(9, 5))

import sqlite3
from pathlib import Path

data = pd.read_csv("transactions.csv")
assert not data.isna().any().any()
with sqlite3.connect(":memory:") as db:
    data.to_sql("transactions", db, index=False)
    summary = pd.read_sql_query(Path("cashflow.sql").read_text(), db, index_col="month")
assert summary.net.sum() == data.cents.sum()
assert (summary.income - summary.spending == summary.net).all()
summary["closing_balance"] = 100000 + summary.net.cumsum()
summary = summary / 100
print(f"Spending exceeded income in {(summary.net < 0).sum()} of 12 months. The year ended with a balance of ${summary.closing_balance.iloc[-1]:,.2f}.")
ax.bar(summary.index.str[-2:], summary.net, color=np.where(summary.net >= 0, "#167b75", "#b85429"))
ax.axhline(0, color="#334155")
ax.set(title="Monthly cash surplus or shortfall", ylabel="Net cash flow (USD)", xlabel="Month of 2025")

summary.round(2).to_csv("summary.csv")
fig.tight_layout()
fig.savefig("chart.png", dpi=160)
