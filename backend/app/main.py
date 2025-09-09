from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.controllers import user, movie

app = FastAPI()

# Configuración de CORS
origins = [
    "http://localhost",
    "http://localhost:5173",  # Agrega la URL y el puerto de tu frontend
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user.router)
app.include_router(movie.router)