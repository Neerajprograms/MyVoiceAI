from enum import Enum
from pydantic import BaseModel, Field, field_validator


class OutputFormat(str, Enum):
    WAV = "wav"
    MP3 = "mp3"


class GenerateSpeechRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Text to convert into speech.",
        examples=["Hello, welcome to MyVoiceAI!"]
    )

    voice: str = Field(
        ...,
        description="Reference voice name (e.g. voice_a).",
        examples=["voice_a"]
    )

    language: str = Field(
        ...,
        description="Language code for speech generation.",
        examples=["en"]
    )

    filename: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Output filename without extension.",
        examples=["welcome_message"]
    )

    output_format: OutputFormat = Field(
        default=OutputFormat.WAV,
        description="Desired audio output format."
    )

    @field_validator("text")
    @classmethod
    def validate_text(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Text cannot be empty or contain only spaces.")

        return value

    @field_validator("filename")
    @classmethod
    def validate_filename(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Filename cannot be empty.")

        return value