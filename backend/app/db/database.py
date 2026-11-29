from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import DATABASE_URL

# Motor de conexion fisica con postgreSQL
engine = create_engine(DATABASE_URL, pool_pre_ping=True) #Verifica que la conexion funcione antes de intentar cualquier cosa

#fabricador de sessiones, son sesiones temporales por peticion
local_session = sessionmaker(autocommit = False, autoflush=False, bind = engine)
#clase base, para que las tabalas herenden propiedades de aqui
base = declarative_base()

#dependencia de Fast api, permite hacer la conexion con la db, hacer peticion y cerrar al terminar
def get_database():
    db = local_session()

    try: 
        yield db
    finally:
        db.close()