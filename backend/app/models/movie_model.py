from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base



class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(200), nullable=False, index=True)
    anio = Column(Integer, nullable=False)
    director = Column(String(150), nullable=False)
    genero = Column(String(100), nullable=False)

    # Relación con usuario
    usuario_id = Column(Integer, ForeignKey("users.id"))
    usuario = relationship("User", back_populates="movies")
