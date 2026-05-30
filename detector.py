import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load dataset
data = pd.read_csv("internships.csv")

# Features and labels
X = data["text"]
y = data["label"]

# Convert text into numbers
vectorizer = CountVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# Train model
model = MultinomialNB()
model.fit(X_vectorized, y)

# Take input from user
message = input("Enter internship message: ")

# Predict
message_vectorized = vectorizer.transform([message])
prediction = model.predict(message_vectorized)

print("\nPrediction:", prediction[0])