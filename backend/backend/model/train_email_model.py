import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report

# Example email dataset
data = {
    "email_text":[
        "Dear user your bank account has been suspended click here to verify",
        "Meeting scheduled tomorrow at 10 am",
        "Urgent verify your PayPal account immediately",
        "Project update attached please review",
        "Your account security alert click link to confirm password",
        "Lunch meeting at office today",
        "Important notice login to confirm your bank details",
        "Reminder about today's presentation"
    ],
    "label":[
        1,  # phishing
        0,  # safe
        1,
        0,
        1,
        0,
        1,
        0
    ]
}

df = pd.DataFrame(data)

X = df["email_text"]
y = df["label"]

# Convert text to numeric vectors
vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=5000
)

X_vec = vectorizer.fit_transform(X)

# Train/Test split
X_train, X_test, y_train, y_test = train_test_split(
    X_vec,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = LogisticRegression(max_iter=200)

model.fit(X_train, y_train)

# Prediction
pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, pred)

print("Email Model Accuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(y_test, pred))

# Save model
joblib.dump(model, "email_model.pkl")

# Save vectorizer
joblib.dump(vectorizer, "email_vectorizer.pkl")

print("\nFiles created:")
print("email_model.pkl")
print("email_vectorizer.pkl")
