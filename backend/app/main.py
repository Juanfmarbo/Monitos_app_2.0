from fastapi import FastAPI
from app.db.database import base,engine

from app.models import ubicaciones, user, horario

base.metadata.create_all(bind=engine)

app = FastAPI (
    title = "Monitos App",
    description= "Backend para maketplace universirario",
    version ="Alpha 1.0.0"
)

@app.get("/")
def root():
    return {"Mensaje": "Monitos-App API esta corriendo correctamente"}