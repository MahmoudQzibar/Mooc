import pandas as pd
from textblob import TextBlob
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt

df = pd.read_csv('amine4.csv')
print(df['reviews'].describe())

df.drop_duplicates(subset=['reviewers', 'reviews'], keep='first', inplace=True)
df.dropna(subset=['reviews'], inplace=True)
df['reviews'] = df['reviews'].str.replace('[^\w\s]', '', regex=True)
df['reviews'] = df['reviews'].str.lower()
df['reviews'] = df['reviews'].str.strip()
df['reviews'].fillna('',inplace=True)
print(df['reviews'].describe())

def calculate_polarity(text):
    if isinstance(text, float):
        text = str(text)
    return TextBlob(text).sentiment.polarity

def classify_review(polarity):
    if polarity > 0.1:
        return 'Positive'
    elif polarity < -0.1:
        return 'Negative'
    else:
        return 'Normal'
    
df['Polarity'] = df['reviews'].apply(calculate_polarity)
df['Sentiment_TextBlob'] = df['Polarity'].apply(classify_review)

X = df['reviews']  
y = df['Sentiment_TextBlob']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

vectorizer = CountVectorizer()
X_train_vectorized = vectorizer.fit_transform(X_train)
X_test_vectorized = vectorizer.transform(X_test)

nb_classifier = MultinomialNB()
nb_classifier.fit(X_train_vectorized, y_train)

predictions = nb_classifier.predict(X_test_vectorized)

accuracy = accuracy_score(y_test, predictions)
print(f'Accuracy: {accuracy:.2f}')

print(classification_report(y_test, predictions))

plt.figure(figsize=(5, 6))
sentiment_counts.plot(kind='bar', color=['green', 'red', 'blue'])
plt.title('Sentiment Distribution')
plt.xlabel('support')
plt.ylabel('Count')
plt.xticks(rotation=0)
plt.show()

