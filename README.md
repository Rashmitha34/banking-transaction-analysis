# Banking Transaction Analysis

Intermediate Python project using synthetic data for 2025.

How much money flowed into and out of a fictional checking account each month? Each row represents one posted transaction. Positive cents are deposits and negative cents are payments. SQL aggregates monthly cash flow. Pandas calculates closing balances from a $1,000 opening balance. The model uses fixed pay and rent with randomized everyday expenses.

## Results from the simulation

Spending exceeded income in 8 of 12 months. The year ended with a balance of $375.70.

![Banking Transaction Analysis](chart.png)

[Input data](transactions.csv) | [Summary table](summary.csv) | [Analysis](analyze.py)

## Run locally

From this folder with Python 3.11 or newer, run

```sh
python -m pip install -r requirements.txt
python analyze.py
```

The analysis checks the data and writes chart.png and summary.csv. Run python generate.py to regenerate the example input with seed 42.

This AI-assisted learning project uses fictional data throughout.
