from database.db import history_collection

def get_history():

    data = list(history_collection.find({},{"_id":0}))

    return data