
from sqlmodel import Session, select
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException

from src.schema.usuario import Usuario
from src.database.model import UsuarioDB


# CREATE - Cadastrar personagem
def cadastrar_usuario(
    usuario: Usuario,
    session: Session
):

    try:
        usuario_db = UsuarioDB(
            **usuario.model_dump(mode="json")
        )

        session.add(usuario_db)
        session.commit()
        session.refresh(usuario_db)

        return usuario_db

    except SQLAlchemyError as e:
        session.rollback()

        raise HTTPException(
            status_code=500,
            detail="Erro ao cadastrar personagem."
        ) from e


# READ - Listar personagens com filtro opcional
def listar_usuarios(
    session: Session,
    casa: str | None = None
):

    consulta = select(UsuarioDB)

    if casa is not None:
        consulta = consulta.where(
            UsuarioDB.casa == casa
        )

    usuarios_db = session.exec(consulta).all()

    return usuarios_db


# READ - Buscar personagem por ID
def buscar_usuario_por_id(
    usuario_id: int,
    session: Session
):

    usuario_db = session.get(UsuarioDB, usuario_id)

    if usuario_db is None:
        raise HTTPException(
            status_code=404,
            detail="Personagem não encontrado."
        )

    return usuario_db


# UPDATE - Modificar personagem
def modificar_usuario(
    usuario_id: int,
    usuario: Usuario,
    session: Session
):

    usuario_db = buscar_usuario_por_id(
        usuario_id,
        session
    )

    try:
        usuario_db.sqlmodel_update(
            usuario.model_dump(mode="json")
        )

        session.commit()
        session.refresh(usuario_db)

        return usuario_db

    except SQLAlchemyError as e:
        session.rollback()

        raise HTTPException(
            status_code=500,
            detail="Erro ao modificar personagem."
        ) from e


# DELETE - Remover personagem
def remover_usuario(
    usuario_id: int,
    session: Session
):

    usuario_db = buscar_usuario_por_id(
        usuario_id,
        session
    )

    try:
        session.delete(usuario_db)
        session.commit()

    except SQLAlchemyError as e:
        session.rollback()

        raise HTTPException(
            status_code=500,
            detail="Erro ao remover personagem."
        ) from e
