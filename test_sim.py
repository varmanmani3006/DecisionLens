import pandas as pd
from simulation import simulate_branch

df_db = pd.read_csv('database.csv')
df_res = pd.read_csv('dea_results.csv')
df = pd.merge(df_db, df_res, on="Branch")

branch = df['Branch'].iloc[-1]
score_orig = df[df['Branch']==branch]['Efficiency_Score'].iloc[0]

score_sim1 = simulate_branch(df, branch, staff_adj=1.0, opcost_adj=1.0)
score_sim2 = simulate_branch(df, branch, staff_adj=0.5, opcost_adj=0.5)

print(f"Orig: {score_orig}")
print(f"Sim1: {score_sim1}")
print(f"Sim2: {score_sim2}")
