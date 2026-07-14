import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_SECRET_KEY")

client = Client(
    API_KEY,
    API_SECRET,
    testnet=True
)

# Synchronize local timestamp with Binance server
server_time = client.get_server_time()
client.timestamp_offset = server_time["serverTime"] - int(__import__("time").time() * 1000)