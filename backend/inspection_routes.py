from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.models.inspection import Inspection
from backend.inspection_schema import InspectionResponse

router = APIRouter(prefix="/inspections", tags=["Inspections"])


@router.post("/")
def create_inspection(
    image_filename: str,
    damage_type: str,
    severity: str,
    confidence: str,
    db: Session = Depends(get_db)
):
    inspection = Inspection(
        image_filename=image_filename,
        damage_type=damage_type,
        severity=severity,
        confidence=confidence
    )

    db.add(inspection)
    db.commit()
    db.refresh(inspection)

    return {
        "message": "Inspection saved successfully",
        "id": inspection.id,
        "image_filename": inspection.image_filename,
        "damage_type": inspection.damage_type,
        "severity": inspection.severity,
        "confidence": inspection.confidence
    }


@router.get("/", response_model=list[InspectionResponse])
def get_inspections(db: Session = Depends(get_db)):
    inspections = db.query(Inspection).order_by(
        Inspection.id.desc()
    ).all()

    return inspections

@router.delete("/{inspection_id}")
def delete_inspection(
    inspection_id: int,
    db: Session = Depends(get_db)
):
    inspection = db.query(Inspection).filter(
        Inspection.id == inspection_id
    ).first()

    if inspection is None:
        return {"message": "Inspection not found"}

    db.delete(inspection)
    db.commit()

    return {
        "message": "Inspection deleted successfully",
        "id": inspection_id
    }
    

@router.get("/{inspection_id}", response_model=InspectionResponse)
def get_inspection_by_id(
    inspection_id: int,
    db: Session = Depends(get_db)
):
    inspection = db.query(Inspection).filter(
        Inspection.id == inspection_id
    ).first()

    if inspection is None:
        from fastapi import HTTPException
        raise HTTPException(
            status_code=404,
            detail="Inspection not found"
        )

    return inspection