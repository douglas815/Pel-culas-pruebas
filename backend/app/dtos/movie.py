from pydantic import BaseModel

class MovieBase(BaseModel):
    titulo: str
    anio: int
    director: str 
    genero: str 

class MovieCreate(MovieBase):
    pass

class MovieResponse(MovieBase):
    id: int
    usuario_id: int

    class Config:
        from_attributes = True
