import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

from utils.preprocessing import transform_text

# ----------------------------
# Load Dataset
# ----------------------------

df = pd.read_csv("data/cleaned_spam.csv")

print("Dataset Loaded Successfully")
print(df.head())

# ----------------------------
# Preprocess Text
# ----------------------------

df["processed_message"] = df["message"].apply(transform_text)

# ----------------------------
# TF-IDF
# ----------------------------

vectorizer = TfidfVectorizer(max_features=5000)

X = vectorizer.fit_transform(df["processed_message"]).toarray()

y = df["label"]

# ----------------------------
# Train Test Split
# ----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ----------------------------
# Models
# ----------------------------

models = {
    "Naive Bayes": MultinomialNB(),
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Linear SVM": LinearSVC(),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(random_state=42)
}

best_model = None
best_accuracy = 0

print("\nModel Comparison")
print("-" * 70)

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions)
    recall = recall_score(y_test, predictions)
    f1 = f1_score(y_test, predictions)

    print(f"\n{name}")
    print(f"Accuracy : {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall   : {recall:.4f}")
    print(f"F1 Score : {f1:.4f}")

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model

# ----------------------------
# Save Best Model
# ----------------------------

joblib.dump(best_model, "models/model.pkl")
joblib.dump(vectorizer, "models/vectorizer.pkl")

print("\n" + "=" * 60)
print("Best Model Saved Successfully!")
print(f"Best Accuracy: {best_accuracy:.4f}")
print("=" * 60)