import joblib

url_model = joblib.load("model/phishing_model.pkl")

sms_model = joblib.load("model/sms_model.pkl")

vectorizer = joblib.load("model/vectorizer.pkl")


def predict_url(features):

    pred = url_model.predict([features])[0]

    prob = url_model.predict_proba([features])[0][1]

    result = "Phishing" if pred == 1 else "Safe"

    return result, round(prob*100,2)


def predict_sms(text):

    text_vec = vectorizer.transform([text])

    pred = sms_model.predict(text_vec)[0]

    prob = sms_model.predict_proba(text_vec)[0][1]

    result = "Spam SMS" if pred == 1 else "Normal SMS"

    return result, round(prob*100,2)


def predict_email(text):

    text_vec = vectorizer.transform([text])

    pred = sms_model.predict(text_vec)[0]

    prob = sms_model.predict_proba(text_vec)[0][1]

    result = "Phishing Email" if pred == 1 else "Safe Email"

    return result, round(prob*100,2)