import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("C:/Users/user/Desktop/cleaned_video_games_new.csv")

sns.set(style="whitegrid")

print("----- DATASET OVERVIEW -----")
print("Shape of dataset:", df.shape)
print("\nColumns in dataset:")
print(df.columns.tolist())

print("\n----- FIRST 5 ROWS -----")
print(df.head())

print("\n----- DATA TYPES -----")
print(df.dtypes)

print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

print("\n----- SUMMARY STATISTICS -----")
print(df.describe())

print("\n----- TOP 10 PLATFORMS -----")
print(df["platform"].value_counts().head(10))

print("\n----- TOP 10 GENRES -----")
print(df["genre"].value_counts().head(10))

print("\n----- TOP 10 PUBLISHERS -----")
print(df["publisher"].value_counts().head(10))

print("\n----- TOP 10 GAMES BY GLOBAL SALES -----")
print(df[["name", "global_sales"]].sort_values(by="global_sales", ascending=False).head(10))

plt.figure(figsize=(10, 6))
sns.histplot(df["global_sales"], bins=30, kde=True, color="skyblue")
plt.title("Distribution of Global Sales")
plt.xlabel("Global Sales")
plt.ylabel("Frequency")
plt.show()

plt.figure(figsize=(10, 6))
sns.countplot(data=df, y="genre", order=df["genre"].value_counts().index, palette="viridis")
plt.title("Number of Games by Genre")
plt.xlabel("Count")
plt.ylabel("Genre")
plt.show()

plt.figure(figsize=(12, 6))
sns.countplot(data=df, x="platform", order=df["platform"].value_counts().index, palette="magma")
plt.title("Number of Games by Platform")
plt.xlabel("Platform")
plt.ylabel("Count")
plt.xticks(rotation=90)
plt.show()

top_publishers = df["publisher"].value_counts().head(10).index
plt.figure(figsize=(10, 6))
sns.countplot(data=df[df["publisher"].isin(top_publishers)], y="publisher", order=top_publishers, palette="coolwarm")
plt.title("Top 10 Publishers by Number of Games")
plt.xlabel("Count")
plt.ylabel("Publisher")
plt.show()

yearly_sales = df.groupby("year_of_release")["global_sales"].sum().reset_index()
plt.figure(figsize=(12, 6))
sns.lineplot(data=yearly_sales, x="year_of_release", y="global_sales", marker="o", color="red")
plt.title("Global Sales Over the Years")
plt.xlabel("Year of Release")
plt.ylabel("Total Global Sales")
plt.show()

plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="critic_score", y="global_sales", alpha=0.6, color="blue")
plt.title("Critic Score vs Global Sales")
plt.xlabel("Critic Score")
plt.ylabel("Global Sales")
plt.show()

plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="user_score", y="global_sales", alpha=0.6, color="orange")
plt.title("User Score vs Global Sales")
plt.xlabel("User Score")
plt.ylabel("Global Sales")
plt.show()

numeric_cols = [
    "year_of_release",
    "na_sales",
    "eu_sales",
    "jp_sales",
    "other_sales",
    "global_sales",
    "critic_score",
    "critic_count",
    "user_score",
    "user_count"
]

plt.figure(figsize=(12, 8))
corr = df[numeric_cols].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()
