import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score, classification_report

from preprocess import clean_text

fake_path = "data/Fake.csv"
true_path = "data/True.csv"

fake = pd.read_csv(fake_path)
true = pd.read_csv(true_path)

fake["label"] = 0
true["label"] = 1

data = pd.concat([fake, true], axis=0)
data = data.sample(frac=1, random_state=42)

data["content"] = data["title"].fillna("") + " " + data["text"].fillna("")
data["content"] = data["content"].apply(clean_text)

x = data["content"]
y = data["label"]

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

vectorizer = TfidfVectorizer(
    max_features=10000,
    ngram_range=(1, 2)
)

x_train_vec = vectorizer.fit_transform(x_train)
x_test_vec = vectorizer.transform(x_test)

model = PassiveAggressiveClassifier(
    max_iter=1000,
    random_state=42
)

model.fit(x_train_vec, y_train)

prediction = model.predict(x_test_vec)
accuracy = accuracy_score(y_test, prediction)

print("Accuracy:", round(accuracy * 100, 2), "%")
print(classification_report(y_test, prediction))

os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/model.pkl")
joblib.dump(vectorizer, "models/vectorizer.pkl")

print("Model saved successfully!")