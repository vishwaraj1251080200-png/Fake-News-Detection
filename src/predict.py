import joblib
import numpy as np

from src.preprocess import clean_text

model = joblib.load("models/model.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def predict_news(news_text):

    cleaned_text = clean_text(news_text)

    text_vector = vectorizer.transform([cleaned_text])

    prediction = model.predict(text_vector)[0]

    score = model.decision_function(text_vector)[0]

    probability = sigmoid(score)

    confidence = round(max(probability, 1 - probability) * 100, 2)

    result = "REAL" if prediction == 1 else "FAKE"

    return result, confidence