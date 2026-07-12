from fastapi import FastAPI, HTTPException
from speech.tts_engine import TTSEngine
from speech.voice_manager import get_voice_path
from speech.file_manager import get_output_path
from models import GenerateSpeechRequest
from config import SUPPORTED_LANGUAGES
from utils.logger import logger

app = FastAPI(
    title="MyVoiceAI",
    description="AI Voice Cloning API using XTTS v2",
    version="1.0.0",
)

engine = TTSEngine()


@app.post("/generate")
def generate_speech(request: GenerateSpeechRequest):

    logger.info("Speech generation request received.")

    if request.language not in SUPPORTED_LANGUAGES.values():
        raise HTTPException(
            status_code=400,
            detail=f"Language '{request.language}' is not supported."
        )

    logger.info(f"Voice: {request.voice}")
    logger.info(f"Language: {request.language}")
    logger.info(f"Output Format: {request.output_format.value}")
    logger.info(f"Generated file: {result.name}")
    voice_path = get_voice_path(request.voice)
    

    output_path = get_output_path(
        filename=request.filename,
        output_format=request.output_format.value,
    )

    try:
        result = engine.generate(
            text=request.text,
            speaker_wav=voice_path,
            language=request.language,
            output_path=output_path,
        )

        return {
            "success": True,
            "message": "Speech generated successfully.",
            "filename": result.name,
            "path": str(result),
        }

    except FileNotFoundError as e:
        logger.error(str(e))
        raise HTTPException(status_code=404, detail=str(e))

    except Exception as e:
        logger.error(f"Speech generation failed: {str(e)}") 
        raise HTTPException(
            status_code=500,
            detail=f"Speech generation failed: {str(e)}"
        )