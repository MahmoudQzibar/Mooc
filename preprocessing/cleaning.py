import pandas as pd

df = pd.read_csv('amine.csv')
print(df['reviews'].describe())

df.drop_duplicates(subset=['reviewers', 'reviews'], keep='first', inplace=True)
df.dropna(subset=['reviews'], inplace=True)
df['reviews'] = df['reviews'].str.replace('[^\w\s]', '', regex=True)
df['reviews'] = df['reviews'].str.lower()
df['reviews'] = df['reviews'].str.strip()

print(df['reviews'].describe())

