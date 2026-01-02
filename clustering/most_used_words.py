import pandas as pd
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.probability import FreqDist

df = pd.read_csv("negative_reviews.csv")

reviews_text = df["reviews"].fillna("").astype(str).str.cat(sep=" ")
tokens = word_tokenize(reviews_text.lower())

stop_words = set(stopwords.words("english"))
filtered_tokens = [w for w in tokens if w.isalnum() and w not in stop_words]

freq_dist = FreqDist(filtered_tokens)
sorted_freq = sorted(freq_dist.items(), key=lambda x: x[1], reverse=True)

for word, freq in sorted_freq[:50]:
    print(f"{word}: {freq}")