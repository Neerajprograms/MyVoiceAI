from pathlib import Path

from TTS.api import TTS

from config import (
    MODEL_NAME,
    USE_GPU,
)


class TTSEngine:
    """
    Handles loading the XTTS model and generating speech.
    """

    def __init__(self):
        print("Loading XTTS model...")

        self.tts = TTS(
            model_name=MODEL_NAME,
            gpu=USE_GPU,
        )

        print("XTTS model loaded successfully.")

    def generate(
        self,
        text: str,
        speaker_wav: str,
        language: str,
        output_path: Path,
    ) -> Path:
        """
        Generate speech and save it to the specified output path.
        """

        self.tts.tts_to_file(
            text=text,
            speaker_wav=speaker_wav,
            language=language,
            file_path=str(output_path),
        )

        return output_path