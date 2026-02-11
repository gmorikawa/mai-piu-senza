import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

MONGO_URI: str = os.getenv('MONGO_URI') or ''
