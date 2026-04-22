# DengueGuard AI — Quick Setup Guide

## ⚡ Fast Setup (5 minutes)

### 1. Prerequisites Check
```bash
python --version          # Should be 3.10+
pip --version            # Should be 23+
```

### 2. Clone & Setup
```bash
git clone https://github.com/YOUR_USERNAME/dengue-ai-assistant.git
cd dengue-ai-assistant
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Get Your API Keys

**Step A: OpenAI API Key**
1. Go to https://platform.openai.com/api-keys
2. Sign up / Log in
3. Click "Create new secret key"
4. Copy the key (starts with `sk-`)
5. Keep it safe (don't share!)

**Step B: MongoDB Connection String**
- **Option 1 (Local):** If MongoDB is running locally: `mongodb://localhost:27017/dengue_ai`
- **Option 2 (Cloud):** Use MongoDB Atlas (free):
  1. Go to https://www.mongodb.com/cloud/atlas
  2. Create account → Create project → Create cluster (free)
  3. Get connection string from "Connect" button
  4. Format: `mongodb+srv://username:password@cluster.mongodb.net/dengue_ai`

### 5. Create .env File
```bash
# Create file: .env
OPENAI_API_KEY=sk-your_key_here
MONGO_URI=mongodb://localhost:27017/dengue_ai
PORT=5001
FLASK_ENV=development
```

### 6. Run the App
```bash
python app.py
```

**Output should show:**
```
✅ MongoDB connected
🚀 Server running on http://localhost:5001
```

### 7. Open in Browser
```
http://localhost:5001
```

---

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'flask'"
```bash
pip install -r requirements.txt
```

### "Failed to connect to MongoDB"
Make sure MongoDB is running:
```bash
# If local MongoDB:
mongod

# Or use MongoDB Atlas (cloud) - update MONGO_URI in .env
```

### "Invalid OpenAI API key"
- Check for spaces in your `.env` file
- Regenerate key from https://platform.openai.com/api-keys
- Ensure key starts with `sk-`

### Port 5001 already in use
Change port in `.env`:
```env
PORT=5002
```

---

## 📝 Testing the App

1. **Chat Tab:**
   - Click "Early dengue symptoms" quick button
   - Type a dengue-related question
   - Press Enter or click Send

2. **Dashboard Tab:**
   - View case statistics
   - See charts for cities and trends
   - Click "AI Assistant" to report a case via chat

3. **API Test (optional):**
```bash
curl -X POST http://localhost:5001/api/report-case \
  -H "Content-Type: application/json" \
  -d '{
    "city": "Lahore",
    "age": 28,
    "gender": "male",
    "severity": "moderate",
    "symptoms": ["fever", "headache"]
  }'
```

---

## 🚀 Deploy to Production

### Option 1: Heroku
```bash
heroku create your-app-name
git push heroku main
```

### Option 2: AWS / Google Cloud
- Use their Flask deployment guides
- Ensure environment variables are set

### Option 3: Docker
```bash
docker build -t dengue-ai .
docker run -p 5001:5001 --env-file .env dengue-ai
```

---

## 📞 Need Help?

- Check README.md for detailed documentation
- Open GitHub Issues for bugs
- Email: support@example.com

---

**Good luck! Let's fight dengue together.** 🦟→❌