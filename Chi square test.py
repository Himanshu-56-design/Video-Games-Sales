import pandas as pd
from scipy.stats import chi2_contingency

df = pd.read_csv("C:/Users/user/Desktop/cleaned_video_games_new.csv")

chi_df = df[df["rating"] != "unknown"]

contingency_table = pd.crosstab(chi_df["genre"], chi_df["rating"])

chi2_stat, p_value, dof, expected = chi2_contingency(contingency_table)

print("CHI-SQUARE TEST RESULTS")
print("Null hypothesis (H0): Genre and rating are independent.")
print("Alternative hypothesis (H1): Genre and rating are associated.")
print("Chi-square statistic:", round(chi2_stat, 4))
print("Degrees of freedom:", dof)
print("p-value:", p_value)

if p_value < 0.05:
    print("Decision: Reject H0")
else:
    print("Decision: Fail to reject H0")

print("\nContingency Table:")
print(contingency_table)
