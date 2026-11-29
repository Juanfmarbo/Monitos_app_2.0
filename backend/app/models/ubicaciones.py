from sqlalchemy import Column, Integer, String
from app.db.database import base

class ubicacion(base):
    __tablename__ = "ubicaciones"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, nullable=False)
    nodo_grafo = Column(String, unique=True, nullable=False)