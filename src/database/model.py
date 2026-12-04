from sqlmodel import SQLModel, Field
from sqlalchemy import CheckConstraint

from src.database.conn import engine


class UsuarioDB(SQLModel, table=True):

    __tablename__ = "usuarios"

    __table_args__ = (
        CheckConstraint(
            "idade >= 0",
            name="check_idade"
        ),
        CheckConstraint(
            "casa IN ('Stark', 'Lannister', 'Targaryen')",
            name="check_casa"
        ),
    )

    id: int | None = Field(
        default=None,
        primary_key=True
    )

    nome: str
    casa: str
    titulo: str
    idade: int
    vivo: bool


def criar_tabela():
    SQLModel.metadata.create_all(engine)