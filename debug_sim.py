import pandas as pd
from app import load_data
from simulation import simulate_branch, INPUT_COLS, OUTPUT_COLS
import numpy as np

df = load_data()
branch = df['Branch'].iloc[-1]
orig = df[df['Branch']==branch]['Efficiency_Score'].iloc[0]

print(f"Orig score: {orig}")
print("Staff actual:", df[df['Branch']==branch]['Staff'].iloc[0])

work = df[["Branch"] + INPUT_COLS + OUTPUT_COLS].dropna().copy()
work[INPUT_COLS + OUTPUT_COLS] = work[INPUT_COLS + OUTPUT_COLS].astype(float)
idx  = work[work["Branch"] == branch].index
row_idx = idx[0]

print("work staff before:", work.loc[row_idx, "Staff"])

work.loc[row_idx, "Staff"] *= 0.5
work.loc[row_idx, "Operating_Cost"] *= 0.5

print("work staff after:", work.loc[row_idx, "Staff"])

X_raw = work[INPUT_COLS].values
k = work.index.get_loc(row_idx)
print("X_raw[k]:", X_raw[k])

score = simulate_branch(df, branch, staff_adj=0.5, opcost_adj=0.5)
print("Simulated score:", score)
