from datetime import datetime
from pydantic import BaseModel, ConfigDict 

class TareaCrear(BaseModel):
    titulo : str 
    descripcion: str | None = None
    completada: bool = False 

class TareaParcial(BaseModel):
    titulo: str | None = None
    descripcion: str | None = None 
    completada: bool | None = None 

class TareaRespuesta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str 
    descripcion: str | None = None
    completada: bool 
    fecha: datetime

class UsuarioCrear(BaseModel):
    nombre: str 
    contraseña: str

class UsuarioRespuesta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str 

                   


