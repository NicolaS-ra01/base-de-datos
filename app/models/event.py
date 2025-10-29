from sqlalchemy import Column, Integer, String, Text, Float, DateTime
from datetime import datetime
from app.config import Base

class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(255), nullable=False)
    descripcion = Column(Text)
    fecha_inicio = Column(DateTime)
    fecha_fin = Column(DateTime)
    ubicacion = Column(String(255))
    latitude = Column(Float)
    longitude = Column(Float)
    tags = Column(String(255))
    source_url = Column(String(255))

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
