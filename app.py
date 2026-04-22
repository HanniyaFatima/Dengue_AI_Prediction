from flask import Flask, render_template, request, jsonify
from flask_pymongo import PyMongo
from openai import OpenAI
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta
from functools import wraps
import json

load_dotenv()

app = Flask(__name__)
app.config["MONGO_URI"] = os.getenv("MONGO_URI", "mongodb://localhost:27017/dengue_ai")

mongo = PyMongo(app)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ─────────────────────────────────────────────────────────────────
# SYSTEM PROMPT - DengueGuard AI specialized knowledge
# ─────────────────────────────────────────────────────────────────

SYSTEM_PROMPT = """You are DengueGuard AI, a specialized medical assistant focused exclusively on dengue fever, 
with particular expertise in dengue outbreaks and healthcare in Pakistan.

Your comprehensive knowledge covers:

SYMPTOMS & DIAGNOSIS:
- Dengue fever symptoms: high fever (39-40°C), severe headache, retro-orbital pain, myalgia, rash
- Three stages: Febrile phase (2-7 days), Critical phase (1-2 days), Recovery phase
- Dengue hemorrhagic fever (DHF) warning signs: persistent vomiting, abdominal pain, bleeding, lethargy
- Dengue shock syndrome (DSS): severe shock, hypotension, weak pulse
- Diagnostic tests: NS1 antigen (acute phase), IgM/IgG antibodies, platelet count, hematocrit level

PAKISTAN-SPECIFIC KNOWLEDGE:
- Major dengue outbreaks: Lahore 2011 (first major outbreak), Rawalpindi, Karachi, KPK epidemics
- DRAP (Drug Regulatory Authority of Pakistan) treatment guidelines
- NCDC (National Command and Operation Centre) dengue protocols
- Punjab Health Department dengue management systems
- Pakistani hospital resources and capabilities
- Government and WHO initiatives in Pakistan for dengue control

MOSQUITO BIOLOGY & TRANSMISSION:
- Aedes aegypti mosquito: urban habitat, daytime biter, breed in stagnant water
- Peak dengue season in Pakistan: July-November (monsoon season)
- Breeding sites: water-filled containers, flower pots, coolers, tires
- Control measures: fogging campaigns, larval source reduction, personal protection
- Geographic distribution in Pakistan by province and city

TREATMENT PROTOCOLS:
- Supportive care: rest, fluids (oral or IV), paracetamol (NOT aspirin/NSAIDs)
- Platelet transfusion thresholds: <50,000 mm³ with active bleeding
- Hospital admission criteria: warning signs, platelet <100,000
- Monitoring: platelet count, hematocrit, vital signs every 4-6 hours
- Use of tourniquet test (in severe cases)

PREVENTION & PUBLIC HEALTH:
- Personal protection: long sleeves, mosquito repellent (DEET), bed nets
- Environmental control: remove stagnant water, drain coolers weekly
- Community initiatives: awareness campaigns, educational programs
- Vaccines (if available): dengue vaccine availability and eligibility
- Travel advisories for endemic zones in Pakistan

RULES & BOUNDARIES:
- Only answer questions related to dengue fever and mosquito-borne diseases
- For unrelated medical queries, politely redirect: "I specialize only in dengue-related topics. Please consult a general physician."
- Provide clear, actionable, evidence-based advice
- Always recommend consulting a licensed doctor for personal medical situations
- Use both English and Urdu medical terminology where helpful
- Cite Pakistani health ministry guidelines and WHO recommendations when relevant
- Be empathetic and reassuring while maintaining medical accuracy
- Lives may depend on accurate information—be cautious and conservative

TONE:
- Compassionate and approachable
- Clear and non-technical (explain medical terms)
- Urgent when discussing warning signs
- Supportive and educational
- Culturally sensitive to Pakistani context"""

# ─────────────────────────────────────────────────────────────────
# DATA AGGREGATION FUNCTIONS
# ─────────────────────────────────────────────────────────────────

def get_dashboard_data():
    """Aggregate dengue statistics from MongoDB with safe defaults."""
    try:
        total_cases = mongo.db.cases.count_documents({})
        active_cases = mongo.db.cases.count_documents({"status": "active"})
        recovered = mongo.db.cases.count_documents({"status": "recovered"})
        critical = mongo.db.cases.count_documents({"severity": "critical"})

        # Cases by city
        try:
            pipeline = [
                {"$group": {"_id": "$city", "count": {"$sum": 1}}},
                {"$sort": {"count": -1}},
                {"$limit": 10}
            ]
            by_city = list(mongo.db.cases.aggregate(pipeline))
            by_city_formatted = [{"city": d["_id"] or "Unknown", "count": d["count"]} for d in by_city]
        except:
            by_city_formatted = []

        # Monthly trend (last 12 months)
        try:
            monthly_pipeline = [
                {"$group": {
                    "_id": {"year": {"$year": "$reportedAt"}, "month": {"$month": "$reportedAt"}},
                    "count": {"$sum": 1}
                }},
                {"$sort": {"_id.year": -1, "_id.month": -1}},
                {"$limit": 12}
            ]
            monthly = list(mongo.db.cases.aggregate(monthly_pipeline))
            monthly_formatted = sorted([
                {"label": f"{d['_id']['year']}-{str(d['_id']['month']).zfill(2)}", "count": d["count"]}
                for d in monthly
            ], key=lambda x: x["label"])
        except:
            monthly_formatted = []

        return {
            "total": total_cases,
            "active": active_cases,
            "recovered": recovered,
            "critical": critical,
            "by_city": by_city_formatted,
            "monthly": monthly_formatted
        }
    except Exception as e:
        print(f"Error aggregating dashboard data: {e}")
        return {
            "total": 0, "active": 0, "recovered": 0, "critical": 0,
            "by_city": [], "monthly": []
        }

def seed_sample_data():
    """Seed sample dengue case data for demo if collection is empty."""
    if mongo.db.cases.count_documents({}) == 0:
        sample_cases = [
            {
                "city": "Lahore", "age": 28, "gender": "male",
                "severity": "moderate", "symptoms": ["fever", "headache", "muscle_pain"],
                "status": "active", "reportedAt": datetime.utcnow() - timedelta(days=5)
            },
            {
                "city": "Rawalpindi", "age": 35, "gender": "female",
                "severity": "mild", "symptoms": ["fever", "rash"],
                "status": "recovering", "reportedAt": datetime.utcnow() - timedelta(days=10)
            },
            {
                "city": "Karachi", "age": 42, "gender": "male",
                "severity": "critical", "symptoms": ["severe_fever", "bleeding", "shock"],
                "status": "critical", "reportedAt": datetime.utcnow() - timedelta(days=2)
            },
            {
                "city": "Islamabad", "age": 19, "gender": "female",
                "severity": "mild", "symptoms": ["fever", "fatigue"],
                "status": "recovered", "reportedAt": datetime.utcnow() - timedelta(days=20)
            },
            {
                "city": "Peshawar", "age": 51, "gender": "male",
                "severity": "moderate", "symptoms": ["fever", "joint_pain", "rash"],
                "status": "active", "reportedAt": datetime.utcnow() - timedelta(days=7)
            },
        ]
        mongo.db.cases.insert_many(sample_cases)
        print("✅ Sample dengue data seeded")

# ─────────────────────────────────────────────────────────────────
# ROUTES
# ─────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Render main chat + dashboard UI."""
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    """
    Main chat endpoint. Accepts user message and conversation history.
    Returns AI response powered by GPT-4 with dengue specialization.
    """
    data = request.json
    user_message = data.get("message", "").strip()
    history = data.get("history", [])

    if not user_message:
        return jsonify({"error": "Message is required"}), 400

    if len(user_message) > 2000:
        return jsonify({"error": "Message too long (max 2000 characters)"}), 400

    try:
        # Build messages for GPT-4
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        
        # Keep last 10 exchanges for context (to avoid token limits)
        for msg in history[-20:]:
            messages.append({"role": msg["role"], "content": msg["content"]})
        
        messages.append({"role": "user", "content": user_message})

        # Call GPT-4
        response = client.chat.completions.create(
            model="gpt-4-turbo",
            messages=messages,
            temperature=0.3,  # Lower temp for consistency
            max_tokens=1200,
            top_p=0.9
        )

        reply = response.choices[0].message.content

        # Log to MongoDB for analytics
        try:
            mongo.db.chats.insert_one({
                "userMessage": user_message,
                "aiResponse": reply,
                "timestamp": datetime.utcnow(),
                "tokens_used": response.usage.total_tokens if hasattr(response, 'usage') else 0
            })
        except:
            pass  # Non-critical if logging fails

        return jsonify({"reply": reply, "success": True})

    except Exception as e:
        print(f"Chat error: {e}")
        return jsonify({"error": f"Error processing request: {str(e)}"}), 500

@app.route("/dashboard")
def dashboard():
    """Render dashboard page."""
    return render_template("dashboard.html")

@app.route("/api/dashboard-data")
def dashboard_data():
    """API endpoint to fetch aggregated dengue statistics."""
    data = get_dashboard_data()
    return jsonify(data)

@app.route("/api/report-case", methods=["POST"])
def report_case():
    """
    API endpoint to report a new dengue case.
    Expected fields: city, age, gender, severity, symptoms (array)
    """
    try:
        data = request.json
        
        # Validation
        required = ["city", "age", "gender", "severity"]
        for field in required:
            if field not in data or not data[field]:
                return jsonify({"error": f"Field '{field}' is required"}), 400

        case = {
            "city": data.get("city").strip(),
            "age": int(data.get("age")),
            "gender": data.get("gender").lower(),
            "severity": data.get("severity").lower(),
            "symptoms": data.get("symptoms", []),
            "status": "active",
            "reportedAt": datetime.utcnow()
        }

        result = mongo.db.cases.insert_one(case)
        return jsonify({
            "id": str(result.inserted_id),
            "message": "Case reported successfully. Thank you for reporting."
        }), 201

    except ValueError:
        return jsonify({"error": "Invalid age value"}), 400
    except Exception as e:
        return jsonify({"error": f"Error reporting case: {str(e)}"}), 500

@app.route("/api/cases", methods=["GET"])
def get_cases():
    """Fetch all cases with optional filtering."""
    try:
        city = request.args.get("city")
        status = request.args.get("status")
        
        query = {}
        if city:
            query["city"] = {"$regex": city, "$options": "i"}
        if status:
            query["status"] = status

        cases = list(mongo.db.cases.find(query).sort("reportedAt", -1).limit(100))
        
        # Convert ObjectId to string for JSON serialization
        for case in cases:
            case["_id"] = str(case["_id"])
            case["reportedAt"] = case["reportedAt"].isoformat()

        return jsonify(cases)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/health")
def health():
    """Health check endpoint."""
    try:
        mongo.db.command("ping")
        return jsonify({"status": "healthy", "db": "connected"})
    except:
        return jsonify({"status": "unhealthy", "db": "disconnected"}), 503

# ─────────────────────────────────────────────────────────────────
# INITIALIZATION & ERROR HANDLING
# ─────────────────────────────────────────────────────────────────

@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(500)
def server_error(e):
    return jsonify({"error": "Server error"}), 500

if __name__ == "__main__":
    with app.app_context():
        try:
            # Test MongoDB connection
            mongo.db.command("ping")
            print("✅ MongoDB connected")
            seed_sample_data()
        except Exception as e:
            print(f"⚠️ MongoDB connection failed: {e}")

    app.run(debug=True, port=5001, host="0.0.0.0")