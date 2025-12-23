from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
import httpx
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta
from google import genai
import time

app = FastAPI(title="Trade Opportunity API")

load_dotenv()

# ---------------- SECURITY ----------------
security = HTTPBearer()
JWT_SECRET = os.getenv("JWT_SECRET", "test_secret")
ALGORITHM = "HS256"


def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[ALGORITHM])
        return payload["user"]
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")


# ---------------- GEMINI CLIENT ----------------
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# ---------------- SESSION & RATE LIMIT ----------------
SESSIONS = {}
CACHE = {}

MAX_REQUESTS = 5
WINDOW_SECONDS = 60

VALID_SECTORS = [
    "technology",
    "pharmaceuticals",
    "agriculture",
    "finance",
    "energy"
]


def rate_limit(user):
    now = time.time()

    if user not in SESSIONS:
        SESSIONS[user] = {
            "requests": [],
            "session_start": now
        }

    # Remove old timestamps
    SESSIONS[user]["requests"] = [
        t for t in SESSIONS[user]["requests"]
        if now - t < WINDOW_SECONDS
    ]

    # Check limit
    if len(SESSIONS[user]["requests"]) >= MAX_REQUESTS:
        raise HTTPException(
            status_code=429,
            detail="Rate limit exceeded. Try again after some time."
        )

    # Log request
    SESSIONS[user]["requests"].append(now)


# ---------------- LOGIN ----------------
@app.get("/login")
def login():
    payload = {
        "user": "student_user",
        "exp": datetime.utcnow() + timedelta(hours=1)
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=ALGORITHM)
    return {"token": token}


# ---------------- ANALYZE ENDPOINT ----------------
@app.get("/analyze/{sector}")
async def analyze_sector(sector: str, user=Depends(verify_token)):

    # Validate input
    sector = sector.lower()
    if sector not in VALID_SECTORS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid sector. Choose from {VALID_SECTORS}"
        )

    # Apply rate limit
    rate_limit(user)

    # Return cached report if exists
    if sector in CACHE:
        return CACHE[sector]

    # Collect market info
    try:
        async with httpx.AsyncClient(timeout=10.0) as client_http:
            response = await client_http.get(
                f"https://duckduckgo.com/?q={sector}+india+market+news"
            )
            market_data = response.text[:2000]
    except:
        market_data = "No live market info available. Use general knowledge."

    # Prompt
    prompt = f"""
    You are a Senior Indian Financial Market Analyst.

    Analyze the {sector} sector in India.

    Data:
    {market_data}

    Return a detailed professional MARKDOWN report:
    - Introduction
    - Current Market Overview
    - Key Trade / Investment Opportunities
    - Risks & Challenges
    - Future Outlook
    - Final Recommendation
    """

    # AI Processing
    try:
        ai_response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=prompt
        )

        report = {
            "sector": sector,
            "generated_on": str(datetime.utcnow()),
            "report_format": "markdown",
            "report": ai_response.text
        }

        CACHE[sector] = report
        return report

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Analysis engine failed: {str(e)}"
        )
