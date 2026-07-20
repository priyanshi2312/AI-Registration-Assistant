import json
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from utils.preprocess import preprocess_text


# -----------------------------
# Load intents
# -----------------------------
with open("data/intents.json", "r", encoding="utf-8") as file:
    data = json.load(file)

training_sentences = []
training_labels = []

# -----------------------------
# Prepare training data
# -----------------------------
for intent in data["intents"]:

    tag = intent["tag"]

    for pattern in intent["patterns"]:

        cleaned_text = " ".join(preprocess_text(pattern))

        training_sentences.append(cleaned_text)

        training_labels.append(tag)

# -----------------------------
# Convert text into numbers
# -----------------------------
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(training_sentences)

# -----------------------------
# Train Machine Learning Model
# -----------------------------
model = LogisticRegression(max_iter=1000)

model.fit(X, training_labels)

# -----------------------------
# Save trained model
# -----------------------------
with open("models/intent_model.pkl", "wb") as file:
    pickle.dump(model, file)

with open("models/vectorizer.pkl", "wb") as file:
    pickle.dump(vectorizer, file)

print("✅ Intent Classification Model Trained Successfully!")