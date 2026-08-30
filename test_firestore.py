"""
test_firestore.py
Confirms your service account key can connect to Firestore
and read/write data, before we build the full agent on top of it.
"""

import firebase_admin
from firebase_admin import credentials, firestore

# Points to the key file you saved in this same folder
cred = credentials.Certificate("firebase-key.json")
firebase_admin.initialize_app(cred)

db = firestore.client()

# Write a test document
db.collection("test").document("connection_check").set({
    "status": "connected",
    "message": "Firestore is talking to Python successfully."
})
print("Write successful.")

# Read it back
doc = db.collection("test").document("connection_check").get()
if doc.exists:
    print("Read successful. Data:", doc.to_dict())
else:
    print("Read failed: document not found.")
