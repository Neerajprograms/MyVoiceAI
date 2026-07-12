from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
VOICE_DIR = BASE_DIR / "voices"

VOICE_MAP = {
    "voice_a": VOICE_DIR / "reference.wav",
    "voice_b": VOICE_DIR / "Neeraj_demoVoice.wav",
    "voice_c": VOICE_DIR / "ramya_voice.wav",
    "voice_d": VOICE_DIR / "Neeraj_demovoice.wav",
}

def get_voice_path(voice_name: str) -> str:
    if voice_name not in VOICE_MAP:
        raise ValueError(f"Voice '{voice_name}' not found.")

    return str(VOICE_MAP[voice_name])