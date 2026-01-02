# src/05_clustering/02_split_clarified_vs_nonclarified.py
import pandas as pd

df = pd.read_csv("negative_reviews.csv")

category_keywords = {
    "non clarifiés": [
        "disappointed", "boring", "bad", "poor", "long",
        "worst", "waste", "annoying", "useless", "horrible"
    ],
    "Problemes clarifiés": [
        "mistakes", "issue", "solve", "harder", "difficult",
        "questions", "complicated", "hard"
    ],
}

df["category"] = "Other"

for category, keywords in category_keywords.items():
    for kw in keywords:
        df.loc[df["reviews"].str.contains(kw, case=False, na=False), "category"] = category

df.to_csv("clustered_reviews1.csv", index=False)
print("Split done. Output: clustered_reviews1.csv")