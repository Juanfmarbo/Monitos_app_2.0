from sqlalchemy import Column, Integer, String, Time, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import base

class Horario(base):
    __tablename__ = "horarios"

    id = Column(Integer, primary_key=True, index=True)
    
    # ForeignKey conecta esta fila con un usuario y una ubicación reales
    usuario_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    ubicacion_id = Column(Integer, ForeignKey("ubicaciones.id"), nullable=False)

    dia_semana = Column(Integer, nullable=False)  # 0 = Lunes ... 6 = Domingo
    hora_inicio = Column(Time, nullable=False)    # Ej: 08:00:00
    hora_fin = Column(Time, nullable=False)       # Ej: 10:00:00
    tipo = Column(String, nullable=False)         # "clase" o "punto_venta"

    # Conexión inversa para navegar fácil en Python
    usuario = relationship("users", back_populates="horarios")
    ubicacion = relationship("Ubicacion")