def extract_email_features(text):

    keywords = [
        "verify",
        "bank",
        "login",
        "password",
        "urgent",
        "click",
        "confirm",
        "security alert"
    ]

    score = 0

    for k in keywords:
        #case insensitive substring macth
        if k in text.lower():
            score += 1

    length = len(text)

    return [score, length]