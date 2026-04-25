import pandas as pd
from scipy.stats import ttest_ind

df = pd.read_csv("C:/Users/user/Desktop/cleaned_video_games_new.csv")

ps2_sales = df[df["platform"] == "ps2"]["global_sales"]
ds_sales = df[df["platform"] == "ds"]["global_sales"]

t_stat, p_value = ttest_ind(ps2_sales, ds_sales, equal_var=False, nan_policy="omit")

print("T-TEST RESULTS")
print("Null hypothesis (H0): Mean global sales of PS2 and DS games are equal.")
print("Alternative hypothesis (H1): Mean global sales of PS2 and DS games are different.")
print("PS2 sample size:", len(ps2_sales))
print("DS sample size:", len(ds_sales))
print("PS2 mean global sales:", round(ps2_sales.mean(), 4))
print("DS mean global sales:", round(ds_sales.mean(), 4))
print("t-statistic:", round(t_stat, 4))
print("p-value:", p_value)

if p_value < 0.05:
    print("Decision: Reject H0")
else:
    print("Decision: Fail to reject H0")
