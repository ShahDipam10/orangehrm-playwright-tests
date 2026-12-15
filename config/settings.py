"""Central configuration. Values come from environment / .env, with demo-site defaults."""
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")

BASE_URL = os.getenv("ORANGEHRM_BASE_URL", "https://opensource-demo.orangehrmlive.com").rstrip("/")
USERNAME = os.getenv("ORANGEHRM_USERNAME", "Admin")
PASSWORD = os.getenv("ORANGEHRM_PASSWORD", "admin123")

AUTH_STATE_FILE = ROOT_DIR / ".auth" / "admin.json"

# The public demo is shared and slow; Playwright's 5s default is too tight.
EXPECT_TIMEOUT_MS = int(os.getenv("EXPECT_TIMEOUT_MS", "15000"))
ACTION_TIMEOUT_MS = int(os.getenv("ACTION_TIMEOUT_MS", "20000"))
NAVIGATION_TIMEOUT_MS = int(os.getenv("NAVIGATION_TIMEOUT_MS", "45000"))
