import firebase_admin
from firebase_admin import credentials, firestore

# Load Firebase key (download JSON from Firebase console)
cred = credentials.Certificate("firebase_key.json")
firebase_admin.initialize_app(cred)

db = firestore.client()

def store_violation(plate_number):
    data = {
        "plate": plate_number,
        "fine": 1000,
        "status": "unpaid"
    }
    db.collection("violations").add(data)