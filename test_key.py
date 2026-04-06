from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

if token:
    print("✅ Token found:", token[:15] + "...")
else:
    print("❌ Token NOT found - check your .env file")