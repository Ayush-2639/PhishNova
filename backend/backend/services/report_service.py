from database.db import history_collection

def generate_report():

    total = history_collection.count_documents({})

    phishing = history_collection.count_documents({"result":{"$regex":"Phishing"}})

    spam = history_collection.count_documents({"result":{"$regex":"Spam"}})

    safe = history_collection.count_documents({"result":{"$regex":"Safe"}})

    return {
        "total_scans":total,
        "phishing_detected":phishing,
        "spam_sms":spam,
        "safe_messages":safe
    }