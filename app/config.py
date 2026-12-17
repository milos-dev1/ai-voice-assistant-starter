"""Application settings loaded from environment variables."""
import os
from dataclasses import dataclass
from dotenv import load_dotenv
load_dotenv()

@dataclass(frozen=True)
class Settings:
    api_key: str = os.getenv("NANOGPT_API_KEY", "")
    base_url: str = os.getenv("NANOGPT_BASE_URL", "https://nano-gpt.com/api/v1").rstrip("/")
    model: str = os.getenv("NANOGPT_MODEL", "chatgpt-4o-latest")
    max_message_chars: int = int(os.getenv("MAX_MESSAGE_CHARS", "4000"))
settings = Settings()
