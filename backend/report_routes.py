from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.models.inspection import Inspection
from io import BytesIO
from fastapi.responses import StreamingResponse

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("/{inspection_id}")
def generate_inspection_report(
    inspection_id: int,
    db: Session = Depends(get_db)
):
    inspection = db.query(Inspection).filter(
        Inspection.id == inspection_id
    ).first()

    if inspection is None:
        raise HTTPException(
            status_code=404,
            detail="Inspection not found"
        )

    return {
        "report_title": "InfraScan Inspection Report",
        "inspection_id": inspection.id,
        "image_filename": inspection.image_filename,
        "damage_type": inspection.damage_type,
        "severity": inspection.severity,
        "confidence": inspection.confidence,
        "inspection_date": inspection.inspection_date,
        "message": "Inspection report generated successfully"
    }

@router.get("/{inspection_id}/pdf")
def download_inspection_pdf(
    inspection_id: int,
    db: Session = Depends(get_db)
):
    inspection = db.query(Inspection).filter(
        Inspection.id == inspection_id
    ).first()

    if inspection is None:
        raise HTTPException(
            status_code=404,
            detail="Inspection not found"
        )

    buffer = BytesIO()

    pdf = SimpleDocTemplate(buffer, pagesize=A4)

    styles = getSampleStyleSheet()
    content = []

    content.append(
        Paragraph("InfraScan Inspection Report", styles["Title"])
    )
    content.append(Spacer(1, 20))

    data = [
        ["Field", "Inspection Details"],
        ["Inspection ID", str(inspection.id)],
        ["Image Filename", str(inspection.image_filename)],
        ["Damage Type", str(inspection.damage_type)],
        ["Severity", str(inspection.severity)],
        ["Confidence", str(inspection.confidence)],
        ["Inspection Date", str(inspection.inspection_date)]
    ]

    table = Table(data, colWidths=[150, 300])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("PADDING", (0, 0), (-1, -1), 10),
    ]))

    content.append(table)
    pdf.build(content)

    buffer.seek(0)

    return StreamingResponse(
        buffer,
        media_type="application/pdf",
        headers={
            "Content-Disposition":
            f"attachment; filename=InfraScan_Report_{inspection_id}.pdf"
        }
    )