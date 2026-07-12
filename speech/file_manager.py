import re
from datetime import datetime
from uuid import uuid4
from config import (
    OUTPUT_DIR,
    MAX_FILENAME_LENGTH,
    SUPPORTED_OUTPUT_FORMATS,
)

def sanitize_filename(filename: str) -> str:
    """
    Convert a user-provided filename into a safe filename.
    """

    filename = filename.strip()

    # Replace spaces with underscores
    filename = filename.replace(" ", "_")

    # Remove characters that are invalid in file names
    filename = re.sub(r'[<>:"/\\|?*]', "", filename)

    # Remove multiple underscores
    filename = re.sub(r"_+", "_", filename)

    # Fallback name
    if not filename:
        filename = "audio"

    return filename[:MAX_FILENAME_LENGTH]


def get_output_path(
    filename: str,
    output_format: str = "wav"
):
    """
    Returns the full output path for the generated audio.
    """

    safe_name = sanitize_filename(filename)

    now = datetime.now()

    month_folder = now.strftime("%Y-%m")

    timestamp = now.strftime("%Y%m%d_%H%M%S")

    output_directory = OUTPUT_DIR / month_folder

    output_directory.mkdir(parents=True, exist_ok=True)

    extension = SUPPORTED_OUTPUT_FORMATS.get(output_format, ".wav")

    unique_id = uuid4().hex[:6].upper()

    final_name = (
        f"{safe_name}_{timestamp}_{unique_id}{extension}"
    )

    return output_directory / final_name