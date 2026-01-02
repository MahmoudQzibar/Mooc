import pandas as pd

file_path = "amine3.csv"  # adapte le nom si besoin
df = pd.read_csv(file_path)

negative_reviews = df[df["Sentiment"] == "Negative"].copy()
output_file = "negative_reviews.csv"

negative_reviews.to_csv(output_file, index=False)
print(f"Negative reviews saved to {output_file}")