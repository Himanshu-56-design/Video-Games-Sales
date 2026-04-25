import pandas as pd

df = pd.read_csv("C:/Users/user/Desktop/Video_Games.csv")

print(df.head())
print(df.info())

df = df.dropna(subset=['Name', 'Year_of_Release'])

if 'User_Score' in df.columns:
    df['User_Score'] = pd.to_numeric(df['User_Score'], errors='coerce')

numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())

categorical_cols = df.select_dtypes(include=['object', 'string']).columns
df[categorical_cols] = df[categorical_cols].fillna('Unknown')

df = df.drop_duplicates()

df['Year_of_Release'] = df['Year_of_Release'].astype(int)

for col in categorical_cols:
    df[col] = df[col].astype(str).str.lower().str.strip()

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

sales_cols = ['na_sales', 'eu_sales', 'jp_sales', 'other_sales', 'global_sales']
for col in sales_cols:
    if col in df.columns:
        df = df[df[col] >= 0]

output_path = "C:/Users/user/Desktop/cleaned_video_games_new.csv"
df.to_csv(output_path, index=False)

print("Data cleaning completed successfully!")
print("Cleaned file saved at:", output_path)
