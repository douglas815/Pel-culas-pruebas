from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.dtos.movie import MovieCreate, MovieResponse
from app.services import movie as crud_movie

router = APIRouter(prefix="/movies", tags=["Movies"])

@router.post("/", response_model=MovieResponse)
def create_movie(movie: MovieCreate, usuario_id: int, db: Session = Depends(get_db)):
    return crud_movie.create_movie(db, movie, usuario_id)

@router.get("/", response_model=list[MovieResponse])
def list_movies(db: Session = Depends(get_db)):
    return crud_movie.get_movies(db)

@router.get("/{movie_id}", response_model=MovieResponse)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    db_movie = crud_movie.get_movie(db, movie_id)
    if not db_movie:
        raise HTTPException(status_code=404, detail="Película no encontrada")
    return db_movie

@router.delete("/{movie_id}")
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = crud_movie.delete_movie(db, movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Película no encontrada")
    return {"msg": "Película eliminada"}
