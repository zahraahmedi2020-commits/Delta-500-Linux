
# Project-21 connection configuration

DEVICE_TYPE = "cisco_ios"

CONNECTION_TIMEOUT = 10

FAST_CLI = False
import os
from dotenv import load_dotenv

load_dotenv()

SSH_HOST = os.getenv("SSH_HOST")
SSH_USERNAME = os.getenv("SSH_USERNAME")
SSH_PASSWORD = os.getenv("SSH_PASSWORD")