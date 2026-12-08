import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("API_KEY")

if api_key:
    print("API key loaded:", api_key[:4] + "****")
else:
    print("API_KEY not found in .env")