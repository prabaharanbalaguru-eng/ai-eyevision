from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image, UnidentifiedImageError
from io import BytesIO
from uuid import uuid4
from hashlib import sha256
from .config import settings
from .schemas import ScreeningRequest, ScreeningResponse

app = FastAPI(title="EyeVision AI API", version="0.1.0", description="Research-first eye image screening workflow; not a diagnostic device.")
app.add_middleware(CORSMiddleware, allow_origins=[x.strip() for x in settings.cors_origins.split(",")], allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["Content-Type", "Authorization"])

@app.get("/health")
def health():
    return {"status": "ok", "environment": settings.app_env}

@app.get("/api/v1/dataset/status")
def dataset_status():
    return {"dataset_id": "mujammil131/eyeDiseasDdetectionModel", "integration": "configured", "audit_required": True, "training_enabled_by_default": False, "clinical_status": "not_validated"}

@app.post("/api/v1/images/validate")
async def validate_image(file: UploadFile = File(...)):
    if file.content_type not in {"image/jpeg", "image/png", "image/webp"}:
        raise HTTPException(415, "Only JPEG, PNG, and WEBP images are accepted")
    raw = await file.read(settings.max_upload_mb * 1024 * 1024 + 1)
    if len(raw) > settings.max_upload_mb * 1024 * 1024:
        raise HTTPException(413, "Image exceeds configured upload limit")
    try:
        image = Image.open(BytesIO(raw))
        image.verify()
    except (UnidentifiedImageError, OSError):
        raise HTTPException(400, "Invalid or unreadable image")
    return {"image_id": str(uuid4()), "sha256": sha256(raw).hexdigest(), "bytes": len(raw), "status": "validated_for_format_only", "note": "Image is not stored by this starter API."}

@app.post("/api/v1/screenings", response_model=ScreeningResponse)
def create_screening(request: ScreeningRequest):
    # Deliberate safe default: no model inference until governance and modality-specific validation are complete.
    return ScreeningResponse(screening_id=str(uuid4()), status="abstained", modality=request.modality,
        message="Research inference is disabled. Confirm consent, image modality, device suitability, and clinical governance before enabling a model.")
