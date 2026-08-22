import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
MOCK_API_URL = os.getenv(
    "MOCK_API_URL",
    "http://127.0.0.1:8080/nft"
)

MRKT_TOKEN = os.getenv("MRKT_TOKEN")
PORTALS_AUTH = os.getenv(
    "PORTALS_AUTH"
)