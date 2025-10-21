# 📌 Email Spam Classifier Project
# Libraries
import pandas as pd
import numpy as np
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

# Download stopwords if not already
nltk.download('stopwords')

# 📌 Step 1: Load Dataset
# Example: Kaggle SMS Spam dataset (rename file to spam.csv and keep in same folder)
data = pd.read_csv("spam.csv", encoding="latin-1")
data = data[['v1', 'v2']]  # keep only necessary columns
data.columns = ['label', 'text']  # rename columns

print("Dataset Loaded ✅")
print(data.head())

# 📌 Step 2: Preprocessing Function
ps = PorterStemmer()
stop_words = set(stopwords.words('english'))

def preprocess(text):
    text = text.lower()  # lowercase
    text = re.sub('[^a-z]', ' ', text)  # remove non-alphabet characters
    words = text.split()
    words = [ps.stem(word) for word in words if word not in stop_words]
    return " ".join(words)

# Apply preprocessing
data['cleaned_text'] = data['text'].apply(preprocess)

# 📌 Step 3: Feature Extraction (TF-IDF)
tfidf = TfidfVectorizer(max_features=3000)
X = tfidf.fit_transform(data['cleaned_text']).toarray()
y = data['label'].map({'ham': 0, 'spam': 1})

# 📌 Step 4: Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# 📌 Step 5: Train Model (Naive Bayes)
model = MultinomialNB()
model.fit(X_train, y_train)

# 📌 Step 6: Predictions & Evaluation
y_pred = model.predict(X_test)

print("\n📊 Model Evaluation:")
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# Confusion Matrix Visualization
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
            xticklabels=["Ham", "Spam"], yticklabels=["Ham", "Spam"])
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix")
plt.show()

# 📌 Step 7: Real-time Prediction Function
def predict_email(text):
    processed = preprocess(text)
    vectorized = tfidf.transform([processed]).toarray()
    prediction = model.predict(vectorized)
    return "Spam" if prediction[0] == 1 else "Ham"

# Test with sample input
print("\n🔎 Real-Time Test:")
sample1 = "Congratulations! You have won a free lottery ticket. Click here to claim now."
sample2 = "Hi John, are we still meeting for lunch tomorrow?"
print(f"Message: {sample1} → Prediction: {predict_email(sample1)}")
print(f"Message: {sample2} → Prediction: {predict_email(sample2)}")