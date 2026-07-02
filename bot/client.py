from dotenv import load_dotenv
from pathlib import Path
import os
from binance.client import Client

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

print("API KEY:", API_KEY)
print("API SECRET:", API_SECRET)

client = Client(
    api_key=API_KEY,
    api_secret=API_SECRET,
    testnet=True
)

def get_client():
    return client