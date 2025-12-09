#ACA TENDREMOS LA INTEGRACION CON LA BASE DE DATOS DE RECUERDOS

from pydantic import BaseModel, Field
from datetime import datetime

class Recuerdo(BaseModel):
    texto: str
    fecha: datetime = Field(default_factory=datetime.now)
