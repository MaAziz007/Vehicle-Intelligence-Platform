
import sys
import uuid
from pathlib import Path

from fastapi import FastAPI, File, Form, UploadFile, HTTPException

# Locate the main project folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

# Import the integrated service
from src.integration.service_record import create_service_record

app = FastAPI(
    title="Vehicle Intelligence Platform API",
    description="AI-powered vehicle detection and service analysis",
    version="1.0"
)

# Folder for uploaded images
UPLOAD_FOLDER = PROJECT_ROOT / "outputs" / "uploads"
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "Vehicle Intelligence Platform API is running",
        "status": "active"
    }


@app.post("/analyze")
async def analyze_vehicle(
    image: UploadFile = File(...),
    customer_message: str = Form(...),
    vehicle_name: str = Form(...)
):
    # Accept common image formats only
    allowed_extensions = {".jpg", ".jpeg", ".png"}

    extension = Path(image.filename or "").suffix.lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Only JPG, JPEG and PNG images are supported."
        )

    # Save uploaded image
    image_path = UPLOAD_FOLDER / f"{uuid.uuid4().hex}{extension}"

    try:
        image_bytes = await image.read()

        if not image_bytes:
            raise HTTPException(
                status_code=400,
                detail="Uploaded image is empty."
            )

        image_path.write_bytes(image_bytes)

        # Run the complete AI pipeline
        result = create_service_record(
            str(image_path),
            customer_message,
            vehicle_name
        )

        return {
            "status": "success",
            "service_record": result
        }

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
    finally:
        if image_path.exists():
            image_path.unlink()
