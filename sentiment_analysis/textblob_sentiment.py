def calculate_polarity(text):
    if isinstance(text, float):
        text = str(text)
    return TextBlob(text).sentiment.polarity

def classify_review(polarity):
    if polarity > 0:
        return 'Positive'
    elif polarity < -0:
        return 'Negative'
    else:
        return 'Normal'
    
df['Polarity'] = df['reviews'].apply(calculate_polarity)
df['Sentiment_TextBlob'] = df['Polarity'].apply(classify_review)