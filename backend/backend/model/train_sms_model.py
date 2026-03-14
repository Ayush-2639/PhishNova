import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

data = pd.read_csv("../datasets/sms_spam.csv")

X = data["message"]
y = data["label"]

vectorizer = TfidfVectorizer()

X_vec = vectorizer.fit_transform(X)

X_train,X_test,y_train,y_test = train_test_split(
    X_vec,y,test_size=0.2,random_state=42
)

model = LogisticRegression()

model.fit(X_train,y_train)

joblib.dump(model,"sms_model.pkl")

joblib.dump(vectorizer,"vectorizer.pkl")