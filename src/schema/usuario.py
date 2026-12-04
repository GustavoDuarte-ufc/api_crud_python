from enum import Enum
from pydantic import BaseModel, Field, ConfigDict


class Casa(str, Enum):
    STARK = "Stark"
    LANNISTER = "Lannister"
    TARGARYEN = "Targaryen"


class Usuario(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    nome: str = Field(min_length=1)
    casa: Casa
    titulo: str
    idade: int = Field(ge=0)
    vivo: bool