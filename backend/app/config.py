import os
from pathlib import Path
from dotenv import load_dotenv

# Load the .env at the repo root
load_dotenv(Path(__file__).resolve().parents[2] / ".env")

DATABASE_URL = os.environ["DATABASE_URL"]
APP_ENV = os.getenv("APP_ENV", "dev")
