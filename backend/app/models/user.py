from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.db.database import base

class user(base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index = True)
    nombre = Column(String, nullable = False)
    email = Column(String, unique= True, index=True, nullable = False)
    password_hash = Column(String, nullable= False)
    es_vendedor = Column(Boolean, default=False)
    creado_en = Column(DateTime, default= lambda: datetime.now(timezone.utc))

    #Relacion de los usuarios con sus horarios.
    horarios = relationship("Horario", back_populates="usuario", cascade = "all, delete-orphan")