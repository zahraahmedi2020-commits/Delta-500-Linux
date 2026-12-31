
import os
from dotenv import load_dotenv

load_dotenv()

# General connection settings
CONNECTION_TIMEOUT = 10
FAST_CLI = False

# Linux SSH configuration
SSH_HOST = os.getenv("SSH_HOST")
SSH_USERNAME = os.getenv("SSH_USERNAME")
SSH_PASSWORD = os.getenv("SSH_PASSWORD")
