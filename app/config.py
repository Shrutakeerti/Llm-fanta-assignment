import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MODEL_NAME = "llama-3.3-70b-versatile"

CHROMA_PATH = "chroma_db"

EMBED_MODEL = "BAAI/bge-small-en-v1.5"

MAX_RETRIES = 2