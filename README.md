
# Trade Opportunities API – FastAPI + Gemini AI

## 📌 Overview
Trade Opportunities API is a FastAPI-based backend service that analyzes Indian market sectors and generates AI-powered **structured Markdown trade reports** using Google Gemini AI.

Users can request analysis for sectors like:
- Pharmaceuticals
- Technology
- Agriculture
- Finance
- Energy

The system fetches live sector context, applies AI analysis, applies security and rate limiting, and returns a professional market report.

---

## 🚀 Features
- ✔ FastAPI Backend
- ✔ JWT Authentication
- ✔ Session Tracking
- ✔ Per-User Rate Limiting
- ✔ Input Validation
- ✔ Gemini AI Integration
- ✔ DuckDuckGo Market Context
- ✔ In-Memory Caching
- ✔ Markdown Report Output
- ✔ Proper Error Handling

---

## 📡 API Endpoints

### 1️⃣ Login – Get JWT Token
```
GET /login
```
**Response**
```json
{
  "token": "your_jwt_token_here"
}
```

---

### 2️⃣ Analyze Sector
```
GET /analyze/{sector}
```

#### 🔒 Authentication Required
Header:
```
Authorization: Bearer <token>
```

#### ✔ Valid Sectors
```
technology
pharmaceuticals
agriculture
finance
energy
```

#### 📌 Output
Returns **Markdown Market Analysis Report**
```json
{
  "sector": "pharmaceuticals",
  "generated_on": "timestamp",
  "report_format": "markdown",
  "report": "## Introduction..."
}
```

---

## 🔐 Security
- JWT authentication
- Token expiry
- Input validation
- Rate limiting per user
- Session tracking
- Error handling

---

## ⏳ Rate Limiting
- **5 requests per minute per user**
- If exceeded → returns HTTP 429

---

## 🧠 AI Model
Uses Google Gemini API  
Example models:
```
models/gemini-2.5-flash 
I used this model

```

---

## 🗂 Storage
- No database used
- In-memory storage only:
  - Sessions
  - Rate limit logs
  - Cached reports

---

## 🛠 Setup Instructions

### 1️⃣ Clone Project
```
git clone your-repo
cd TradeAPI
```

### 2️⃣ Create Virtual Environment
```
python -m venv env
env\Scripts\activate
```

---

### 3️⃣ Install Requirements
```
pip install -r requirements.txt
```

---

### 4️⃣ Create `.env`
```
GEMINI_API_KEY=YOUR_KEY
JWT_SECRET=test_secret
```

---

### 5️⃣ Run App
```
uvicorn main:app --reload
```

---

### 6️⃣ Open Docs
```
http://127.0.0.1:8000/docs
```

---

## 🧪 Testing Steps
1️⃣ Call `/login` → Get token  
2️⃣ Click **Authorize**  
3️⃣ Enter:
```
Bearer your_token
```
4️⃣ Call:
```
/analyze/pharmaceuticals
```

---

## ⚠️ Error Handling
| Case | Response |
|-----|--------|
No token | 401 Unauthorized |
Invalid sector | 400 Bad Request |
Rate limit exceeded | 429 Too Many Requests |
AI Error | 500 Internal Server Error |

---

## 📌 Tools & Technologies
- FastAPI
- Python
- JWT / python-jose
- Google Gemini AI
- HTTPX
- dotenv
- Uvicorn

---

## 🏁 Conclusion
This project demonstrates:
- AI Integration
- Secure FastAPI development
- Real-world market data usage
- Scalable architecture
- Production-ready coding approach

---

## 👨‍💻 Developer
**Gopichand Thammi Setty**
