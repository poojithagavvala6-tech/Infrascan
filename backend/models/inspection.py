from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from backend.database.connection import Base


class Inspection(Base):
    __tablename__ = "inspections"

    id = Column(Integer, primary_key=True, index=True)
    image_filename = Column(String, nullable=True)
    damage_type = Column(String, nullable=True)
    severity = Column(String, nullable=True)
    confidence = Column(String, nullable=True)
    inspection_date = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )