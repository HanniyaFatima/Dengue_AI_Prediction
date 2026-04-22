"""
Optional script to seed more realistic dengue data into MongoDB.
Run: python data/seed_data.py
"""

from pymongo import MongoClient
from datetime import datetime, timedelta
import random

MONGO_URI = "mongodb://localhost:27017/dengue_ai"
client = MongoClient(MONGO_URI)
db = client["dengue_ai"]

CITIES = ["Lahore", "Rawalpindi", "Karachi", "Islamabad", "Peshawar", "Multan", "Faisalabad", "Quetta"]
SYMPTOMS = [
    "fever", "headache", "muscle_pain", "rash", "joint_pain",
    "nausea", "vomiting", "fatigue", "abdominal_pain", "bleeding"
]
SEVERITIES = ["mild", "moderate", "severe", "critical"]
STATUSES = ["active", "recovering", "recovered"]

def seed_cases(count=100):
    """Generate and insert sample dengue cases."""
    cases = []
    base_date = datetime.utcnow() - timedelta(days=90)
    
    for i in range(count):
        case = {
            "city": random.choice(CITIES),
            "age": random.randint(5, 85),
            "gender": random.choice(["male", "female"]),
            "severity": random.choice(SEVERITIES),
            "symptoms": random.sample(SYMPTOMS, random.randint(2, 5)),
            "status": random.choice(STATUSES),
            "reportedAt": base_date + timedelta(days=random.randint(0, 90))
        }
        cases.append(case)
    
    result = db.cases.insert_many(cases)
    print(f"✅ Inserted {len(result.inserted_ids)} cases")

def seed_chats(count=20):
    """Generate and insert sample chat logs."""
    chats = [
        {
            "userMessage": "What are the early symptoms of dengue?",
            "aiResponse": "Early dengue symptoms typically appear 3-7 days after infection...",
            "timestamp": datetime.utcnow() - timedelta(hours=i),
            "tokens_used": random.randint(100, 500)
        }
        for i in range(count)
    ]
    result = db.chats.insert_many(chats)
    print(f"✅ Inserted {len(result.inserted_ids)} chat logs")

if __name__ == "__main__":
    print("🌱 Seeding dengue data...")
    try:
        # Clear existing data (optional)
        print("Clearing existing data...")
        db.cases.delete_many({})
        db.chats.delete_many({})
        
        seed_cases(150)
        seed_chats(30)
        print("✅ Data seeding complete!")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure MongoDB is running: mongod")