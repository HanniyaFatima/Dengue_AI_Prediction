# 🦟 DengueGuard AI — Intelligent Dengue Assistant for Pakistan

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.3-black?style=flat-square&logo=flask)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-purple?style=flat-square&logo=openai)
![MongoDB](https://img.shields.io/badge/MongoDB-6.x-green?style=flat-square&logo=mongodb)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

> A specialized AI-powered chatbot and data dashboard for dengue fever awareness and case tracking, with expertise in Pakistan's healthcare system and dengue outbreaks.

---

## 📌 Overview

**DengueGuard AI** is a domain-specific LLM application built on OpenAI's GPT-4 API with a custom system prompt engineered for dengue fever expertise, specifically tailored to Pakistan's healthcare context, common dengue hotspots, and clinical protocols.

The application provides two core features:

1. **🤖 Specialized AI Chatbot** — Answers comprehensive questions about dengue symptoms, diagnosis, treatment protocols, and prevention with Pakistan-specific knowledge
2. **📊 Live Data Dashboard** — Visualizes dengue case data aggregated from MongoDB with city-wise distribution and monthly trends

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🧠 GPT-4 Powered | Domain-specialized LLM with dengue expertise |
| 🇵🇰 Pakistan-Focused | DRAP guidelines, NCDC protocols, regional outbreak history |
| 💬 Intelligent Chat | Understands symptoms, diagnosis, treatment, prevention |
| 📊 Case Dashboard | Real-time visualization of dengue cases by city and time |
| ⚠️ Warning Signs Panel | Quick reference for emergency symptoms |
| 🎯 Quick Questions | Pre-loaded common queries for fast access |
| 📍 Case Reporting | API endpoint to report new dengue cases |
| 📈 Analytics | Aggregated statistics with monthly trends |

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| **Backend** | Python 3.10+, Flask 2.3 |
| **AI / LLM** | OpenAI GPT-4 API with custom system prompt |
| **Database** | MongoDB 6.x (via Flask-PyMongo) |
| **Frontend** | HTML5, CSS3, Chart.js, Vanilla JavaScript |
| **Config** | python-dotenv |

---

## 🧠 AI System Prompt Engineering

The chatbot is constrained to dengue-related topics using a carefully engineered system prompt covering:

### Medical Knowledge
- Dengue symptoms (febrile, critical, recovery phases)
- Diagnostic methods (NS1, IgM/IgG, platelet count)
- Treatment protocols and warning signs
- Hemorrhagic fever (DHF) and dengue shock syndrome (DSS)

### Pakistan-Specific Context
- Major outbreaks: Lahore 2011, Rawalpindi, Karachi, KPK regions
- DRAP (Drug Regulatory Authority) treatment guidelines
- NCDC (National Command and Operation Centre) protocols
- Punjab Health Department systems
- Government and WHO initiatives

### Vector Biology
- Aedes aegypti mosquito behavior
- Peak dengue season: July-November
- Breeding site identification and control
- Larval source reduction strategies

### Prevention & Community Health
- Personal protection measures
- Environmental control methods
- Awareness campaigns
- Vaccine availability

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- pip / poetry
- MongoDB (local or MongoDB Atlas)
- OpenAI API key

---

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/dengue-ai-assistant.git
cd dengue-ai-assistant
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=sk-your_openai_api_key_here
MONGO_URI=mongodb://localhost:27017/dengue_ai
PORT=5001
FLASK_ENV=development
```

**Get your API keys:**

- **OpenAI API Key** → [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
- **MongoDB Atlas** → [mongodb.com/cloud/atlas](https://mongodb.com/cloud/atlas) (free tier available)

### 5. Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://localhost:5001
```

---

## 📁 Project Structure

```
dengue-ai-assistant/
│
├── app.py                      # Flask app, routes, API endpoints
├── templates/
│   └── index.html              # Combined chat + dashboard UI
├── static/                     # CSS, JS (if external files)
├── data/
│   └── seed_data.py            # Optional: seeder for demo data
├── .env                        # API keys (NOT committed)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🔌 API Endpoints

### Chat
| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/chat` | Send message, receive AI response |

**Request:**
```json
{
  "message": "What are the warning signs of severe dengue?",
  "history": [
    { "role": "user", "content": "..." },
    { "role": "assistant", "content": "..." }
  ]
}
```

**Response:**
```json
{
  "reply": "The warning signs of severe dengue include...",
  "success": true
}
```

### Dashboard
| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/dashboard-data` | Aggregated case statistics |

**Response:**
```json
{
  "total": 450,
  "active": 120,
  "recovered": 310,
  "critical": 20,
  "by_city": [
    { "city": "Lahore", "count": 150 },
    { "city": "Rawalpindi", "count": 95 }
  ],
  "monthly": [
    { "label": "2024-01", "count": 45 },
    { "label": "2024-02", "count": 52 }
  ]
}
```

### Case Reporting
| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/report-case` | Report a new dengue case |

**Request:**
```json
{
  "city": "Lahore",
  "age": 28,
  "gender": "male",
  "severity": "moderate",
  "symptoms": ["fever", "headache", "muscle_pain"]
}
```

**Response:**
```json
{
  "id": "507f1f77bcf86cd799439011",
  "message": "Case reported successfully."
}
```

### Other
| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/health` | Health check |
| `GET` | `/api/cases` | Get all cases (optional filters: city, status) |

---

## 🗄️ MongoDB Schema

### Cases Collection
```json
{
  "_id": ObjectId,
  "city": String,
  "age": Number,
  "gender": String,
  "severity": "mild|moderate|critical",
  "symptoms": [String],
  "status": "active|recovering|recovered",
  "reportedAt": DateTime
}
```

### Chats Collection (Log)
```json
{
  "_id": ObjectId,
  "userMessage": String,
  "aiResponse": String,
  "timestamp": DateTime,
  "tokens_used": Number
}
```

---

## 💬 Example Conversations

### Example 1: Symptom Query
**User:** "What are early dengue symptoms?"

**AI Response:** Comprehensive answer covering fever, headache, muscle pain, rash, warning signs, and when to seek hospital care.

### Example 2: Pakistan-Specific
**User:** "Which hospitals in Lahore treat dengue?"

**AI Response:** Guidance on DRAP-accredited facilities, typical treatment protocols, and what to expect.

### Example 3: Prevention
**User:** "How to prevent dengue during monsoon season?"

**AI Response:** Actionable tips on mosquito control, environmental measures, personal protection specific to July-November peak season.

---

## ⚠️ Important Disclaimer

**DengueGuard AI is an informational tool only.** It does not replace professional medical advice.

- Always consult a licensed physician for personal medical situations
- In emergencies, immediately visit the nearest hospital or call **1122** (Pakistan emergency)
- For critical warning signs (severe pain, bleeding, shock), do NOT rely on AI—seek immediate hospital care

---

## 📊 Sample Dashboard Data

On first run, the app seeds sample dengue case data:

```json
[
  { "city": "Lahore", "age": 28, "severity": "moderate", "status": "active" },
  { "city": "Rawalpindi", "age": 35, "severity": "mild", "status": "recovering" },
  { "city": "Karachi", "age": 42, "severity": "critical", "status": "critical" }
]
```

This allows you to see the dashboard in action immediately without having to report cases manually.

---

## 🚫 Common Issues

| Problem | Solution |
|---|---|
| `Module not found: openai` | Run `pip install -r requirements.txt` again |
| MongoDB connection error | Ensure MongoDB is running (`mongod` command) or update `MONGO_URI` in `.env` |
| `Invalid API key` | Double-check your OpenAI key doesn't have spaces; regenerate if needed |
| Slow chat responses | GPT-4 is slower than GPT-3.5; consider changing model in `app.py` if needed |
| Chart.js not loading | Check internet connection (CDN dependency) |

---

## 🔄 How It Works

1. **User Query** → Chat interface sends message + history to backend
2. **AI Processing** → Flask calls GPT-4 with dengue system prompt
3. **Response Generation** → GPT-4 generates specialized response
4. **Logging** → Conversation stored in MongoDB for analytics
5. **Display** → Response rendered in chat UI with formatting

---

## 📈 Future Enhancements

- [ ] Multi-language support (Urdu)
- [ ] SMS chatbot integration (Pakistani telcos)
- [ ] Real hospital partnerships for case verification
- [ ] Predictive outbreak modeling
- [ ] WhatsApp bot integration
- [ ] Mobile app (React Native)

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 👤 Author

**Your Name**
- GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)
- LinkedIn: [your-linkedin](https://linkedin.com/in/your-linkedin)
- Email: your.email@example.com

---

## 🙏 Acknowledgments

- OpenAI GPT-4 for powerful language understanding
- MongoDB for flexible data storage
- Pakistan's NCDC and health officials for dengue guidelines
- WHO for international dengue protocols

---

## 📞 Support

For issues or questions:
1. Check the [Common Issues](#-common-issues) section
2. Open a GitHub Issue with details
3. Email: support@dengueghostai.pk (fictional)

---

**Stay safe. Stay informed. Together, we fight dengue.** 🦟→❌