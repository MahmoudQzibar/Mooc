import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("problemclarifies.csv")

category_keywords = {
    "Instruction support": ["help", "technical"],
    "Platform": ["platform", "website", "app", "login", "bug", "errors"],
    "E-course quality": ["course", "content", "videos", "lectures", "learn", "learning", "information", "informations"],
    "Evaluation quality": ["quiz", "quizzes", "evaluation", "test", "grade", "exercise", "exercises", "questions"],
    "Professor quality": ["professor", "teaching", "teacher", "students"],
}

df["category"] = "Other"
for category, keywords in category_keywords.items():
    for kw in keywords:
        df.loc[df["reviews"].str.contains(kw, case=False, na=False), "category"] = category

df.to_csv("clustered_problemesclarifies.csv", index=False)

counts = df["category"].value_counts()
print(counts)

ax = counts.plot(kind="bar")
ax.set_title("Distribution of Reviews")
ax.set_xlabel("Categories")
ax.set_ylabel("Number of Reviews")
plt.tight_layout()
plt.show()
