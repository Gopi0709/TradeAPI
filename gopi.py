from google import genai
import os
from dotenv import load_dotenv

load_dotenv()   # <-- VERY IMPORTANT

api_key = os.getenv("GEMINI_API_KEY")
print("API KEY FOUND?", bool(api_key))

client = genai.Client(api_key=api_key)

for m in client.models.list():
    print(m.name)
