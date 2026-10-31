from datetime import datetime
from pydantic import BaseModel, ConfigDict


class InspectionResponse(BaseModel):
    id: int
    image_filename: str | None = None
    damage_type: str | None = None
    severity: str | None = None
    confidence: str | None = None
    inspection_date: datetime | None = None

    model_config = ConfigDict(from_attributes=True)