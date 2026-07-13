from pathlib import Path

# ==========================
# Project Directories
# ==========================

BASE_DIR = Path(__file__).resolve().parent

VOICES_DIR = BASE_DIR / "voices"

OUTPUT_DIR = BASE_DIR / "output"


# ==========================
# Audio file type
# ==========================

SUPPORTED_OUTPUT_FORMATS = {
    "wav": ".wav",
    "mp3": ".mp3",
}

DEFAULT_OUTPUT_FORMAT = "wav"

# ==========================
# XTTS Configuration
# ==========================

MODEL_NAME = "tts_models/multilingual/multi-dataset/xtts_v2"

DEFAULT_LANGUAGE = "en"

USE_GPU = False

# ==========================
# Audio Configuration
# ==========================

OUTPUT_EXTENSION = ".wav"

MAX_FILENAME_LENGTH = 100

# ==========================
# Supported Languages
# ==========================

SUPPORTED_LANGUAGES = {
   "English": "en",
    "Hindi": "hi",
    "Japanese": "ja",
    "Korean": "ko",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
}
