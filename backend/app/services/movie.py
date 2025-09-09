from sqlalchemy.orm import Session
from app.models.movie_model import Movie
from app.dtos.movie import MovieCreate

def create_movie(db: Session, movie: MovieCreate, usuario_id: int):
    db_movie = Movie(**movie.dict(), usuario_id=usuario_id)
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie

def get_movies(db: Session):
    return db.query(Movie).all()

def get_movie(db: Session, movie_id: int):
    return db.query(Movie).filter(Movie.id == movie_id).first()

def delete_movie(db: Session, movie_id: int):
    movie = get_movie(db, movie_id)
    if movie:
        db.delete(movie)
        db.commit()
    return movie
