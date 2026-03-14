import re

def extract_sms_features(text):

    features = []

    features.append(len(text))

    links = re.findall(r'http[s]?://', text)
    features.append(len(links))

    spam_words = [
        "win",
        "free",
        "offer",
        "click",
        "lottery",
        "urgent",
        "money"
    ]

    score = 0

    for word in spam_words:
        if word in text.lower():
            score += 1

    features.append(score)

    return features