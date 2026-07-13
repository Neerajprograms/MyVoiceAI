from fastapi import FastAPI, HTTPException
from speech.tts_engine import TTSEngine
from speech.voice_manager import ( get_voice_path, get_available_voices,)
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

@app.get(
    "/voices",
    summary="Get available voices",
    description="Returns all available voice profiles.",
    tags=["Voices"],
)
def list_voices():

    logger.info("Fetching available voices.")

    return {
        "voices": get_available_voices()
    }

@app.get(
    "/Languages",
    summary="Get available Languages",
    description="Returns all available Languages profiles.",
    tags=["languages"],
)
def list_languages():

    logger.info("Fetching available languages.")

    return {
        "Languages": SUPPORTED_LANGUAGES
    }

@app.get(
    "/health",
    summary="Health Check",
    description="Checks whether the API is running.",
    tags=["System"],
)
def health_check():

    logger.info("Health check requested.")

    return {
        "status": "healthy",
        "message": "MyVoiceAI API is running successfully."
    }

@app.post(
    "/generate",
    summary="Generate speech from text",
    description="Generates speech using a selected reference voice and language.",
    tags=["Speech Generation"],
)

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
    

    

    output_path = get_output_path(
        filename=request.filename,
        output_format=request.output_format.value,
    )


    try:

        voice_path = get_voice_path(request.voice)

        result = engine.generate(
            text=request.text,
            speaker_wav=voice_path,
            language=request.language,
            output_path=output_path,
        )

        logger.info(f"Generated file: {result.name}")
        logger.info("Speech generated successfully.")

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