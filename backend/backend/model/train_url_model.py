import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# This script loads a phishing URLs dataset, 
# preprocesses it (drops 'label' column for features X, uses 'label' for y),
#  splits into train/test, trains a RandomForestClassifier, evaluates accuracy, and saves the model as "phishing_model.pkl".
data = pd.read_csv("../datasets/phishing_urls.csv")

X = data.drop("label", axis=1)
y = data["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
#RandomForestClassifier: An ensemble machine learning algorithm that builds multiple decision trees (a "forest")
#  during training and outputs the class (phishing/not phishing) that is the mode of the classes (classification) from individual trees.
#n_estimators=200: Hyperparameter setting number of trees in the forest to 200.
model = RandomForestClassifier(n_estimators=200)

model.fit(X_train, y_train)

pred = model.predict(X_test)

acc = accuracy_score(y_test, pred)
#here check the accuracyto train the model

print("Accuracy:", acc)

joblib.dump(model, "phishing_model.pkl")
