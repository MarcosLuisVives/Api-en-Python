from fastapi import FastAPI
from app.routers import empleados, departamentos, sedes
from app.db.session import engine
from sqlmodel import SQLModel


app = FastAPI()

# Crear tablas
def init_db():
    SQLModel.metadata.create_all(engine)

init_db()

app.include_router(empleados.router)
app.include_router(departamentos.router)
app.include_router(sedes.router)
