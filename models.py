from enum import Enum
from pydantic import BaseModel, Field


class OutputFormat(str, Enum):
    WAV = "wav"
    MP3 = "mp3"


class GenerateSpeechRequest(BaseModel):
    text: str = Field(..., min_length=1)
    voice: str
    language: str
    filename: str
    output_format: OutputFormat = OutputFormat.WAV
    