#Importar 
from fastapi import FastAPI, HTTPException
from middlewares.error import Error
from routers.movie import movie_router
from routers.auth import auth_router
from config.db import get_connection

#Instancia
app = FastAPI()
app.title = 'Ejemplo FastApi'
app.version = '0.0.1'

app.add_middleware(Error)
app.include_router(movie_router)
app.include_router(auth_router)


@app.get("/health")
def health():
    return {"status": "ok"}
