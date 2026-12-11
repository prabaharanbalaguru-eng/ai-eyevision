from pydantic import BaseModel, Field
from typing import Literal

Modality = Literal["anterior_segment", "fundus", "oct", "unknown"]

class ScreeningRequest(BaseModel):
    image_id: str = Field(min_length=1, max_length=128)
    modality: Modality
    consent_record_id: str = Field(min_length=1, max_length=128)

class ScreeningResponse(BaseModel):
    screening_id: str
    status: Literal["research_only", "abstained"]
    modality: Modality
    message: str
    predictions: list[dict] = []
    clinician_review_required: bool = True
    diagnosis_provided: bool = False
