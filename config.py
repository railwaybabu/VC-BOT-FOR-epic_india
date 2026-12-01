# Credentials come from environment variables (set them in Railway Variables).
import os

API_ID = os.getenv("API_ID", "0")
API_HASH = os.getenv("API_HASH", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")
STRING_SESSION = os.getenv("STRING_SESSION", "")

OWNER_ID = int(os.getenv("OWNER_ID", "6554632455"))

DATABASE = "musicbot.sqlite3"
DOWNLOAD_DIR = "downloads"
MAX_QUEUE = 40
IDLE_TIMEOUT = 300
