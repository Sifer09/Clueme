from dataclasses import dataclass
import os
from dotenv import load_dotenv

@dataclass(frozen=True)
class Config:
    api_key: str
    base_url: str
    model: str
    capture_hotkey: str
    quit_hotkey: str
    reset_hotkey: str

def load_config() -> Config:
    load_dotenv()
    return Config(
        api_key=os.getenv("AI_API_KEY", "").strip(),
        base_url=os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai/").strip(),
        model=os.getenv("AI_MODEL", "gemini-2.5-flash").strip(),
        capture_hotkey=os.getenv("CAPTURE_HOTKEY", "alt+enter").strip(),
        quit_hotkey=os.getenv("QUIT_HOTKEY", "ctrl+alt+q").strip(),
        reset_hotkey=os.getenv("RESET_HOTKEY", "ctrl+alt+r").strip(),
    )
