import pandas as pd

df_edu = pd.read_csv("edat_lfse_03__custom_25716534_linear_2_0.csv")
print(df_edu.head())
df_grad = pd.read_csv("educ_uoe_grad04__custom_25811010_linear_2_0.csv")
print(df_grad.head())
df_ict = pd.read_csv("isoc_sks_itsps__custom_25811844_linear_2_0.csv")
print(df_ict.head())