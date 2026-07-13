from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
VOICE_DIR = BASE_DIR / "voices"

VOICE_MAP = {
    "voice_a": VOICE_DIR / "reference.wav",
    "voice_b": VOICE_DIR / "Neeraj_demoVoice.wav",
    "voice_c": VOICE_DIR / "voice_preview_stan lee™.wav",
}

def get_voice_path(voice_name: str) -> str:
    if voice_name not in VOICE_MAP:
        raise FileNotFoundError(f"Voice '{voice_name}' not found.")

    voice_path = VOICE_MAP[voice_name]

    if not voice_path.exists():
        raise FileNotFoundError(
            f"Requested voice '{voice_name}' is not available."
        )
    
    return str(voice_path)

def get_available_voices() -> list[str]:
    """
    Returns all available voice names.
    """
    return list(VOICE_MAP.keys())