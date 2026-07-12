from speech.tts_engine import TTSEngine
from speech.voice_manager import get_voice_path
from speech.file_manager import get_output_path

# Load the engine
engine = TTSEngine()

# Get the reference voice
voice_path = get_voice_path("voice_d")

# Decide where to save the output
output_path = get_output_path(
    filename="Test Voice",
    output_format="wav"
)

# Generate speech
result = engine.generate(
    text="Hello, welcome to My Voice AI. This is a backend integration test.",
    speaker_wav=voice_path,
    language="en",
    output_path=output_path,
)

print("Generated file:", result)