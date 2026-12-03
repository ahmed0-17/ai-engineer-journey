import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

OUTPUT_TOKEN_LIMIT = int(os.getenv("OUTPUT_TOKEN_LIMIT", "1200"))
CONTEXT_TOKEN_LIMIT=int(os.getenv("CONTEXT_TOKEN_LIMIT","2000"))

LLM_MODEL = os.getenv("LLM_MODEL", "").strip()
LLM_TIMEOUT = float(os.getenv("LLM_TIMEOUT", "30"))

if not LLM_MODEL:
    raise ValueError("LLM_MODEL is missing!")

if LLM_TIMEOUT <= 0:
    raise ValueError("LLM_TIMEOUT must be greater than 0!")

if not GROQ_API_KEY or not GROQ_API_KEY.strip():
    raise ValueError("GROQ_API_KEY is missing!")

if OUTPUT_TOKEN_LIMIT <= 0:
    raise ValueError("OUTPUT_TOKEN_LIMIT must be greater than 0!")

if CONTEXT_TOKEN_LIMIT<=0:
    raise ValueError("CONTEXT_TOKEN_LIMIT must be greater than 0!")

if OUTPUT_TOKEN_LIMIT > CONTEXT_TOKEN_LIMIT:
    raise ValueError(
        "OUTPUT_TOKEN_LIMIT cannot exceed CONTEXT_TOKEN_LIMIT!"
    )