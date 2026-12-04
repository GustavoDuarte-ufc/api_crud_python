
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, Response, status
from sqlmodel import Session

from src.database.conn import get_session
from src.database.model import criar_tabela, UsuarioDB
from src.schema.usuario import Usuario, Casa

from src.service.crud import (
    cadastrar_usuario,
    listar_usuarios,
    buscar_usuario_por_id,
    modificar_usuario,
    remover_usuario
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_tabela()
    yield


app = FastAPI(
    title="API Westeros",
    lifespan=lifespan
)


# POST - 201
@app.post(
    "/personagens",
    status_code=status.HTTP_201_CREATED,
    response_model=UsuarioDB
)
def criar_personagem(
    usuario: Usuario,
    session: Session = Depends(get_session)
):
    return cadastrar_usuario(usuario, session)


@app.get(
    "/personagens",
    status_code=200,
    response_model=list[UsuarioDB]
)
def listar_personagens(
    casa: Casa | None = None,
    session: Session = Depends(get_session)
):
    return listar_usuarios(
        session,
        casa.value if casa is not None else None
    )


# GET POR ID - 200 ou 404
@app.get(
    "/personagens/{id}",
    status_code=status.HTTP_200_OK,
    response_model=UsuarioDB,
    responses={404: {"description": "Personagem não encontrado"}}
)
def buscar_personagem(
    id: int,
    session: Session = Depends(get_session)
):
    return buscar_usuario_por_id(id, session)


# PUT - 200 ou 404
@app.put(
    "/personagens/{id}",
    status_code=status.HTTP_200_OK,
    response_model=UsuarioDB,
    responses={404: {"description": "Personagem não encontrado"}}
)
def atualizar_personagem(
    id: int,
    usuario: Usuario,
    session: Session = Depends(get_session)
):
    return modificar_usuario(id, usuario, session)


# DELETE - 204 ou 404
@app.delete(
    "/personagens/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={404: {"description": "Personagem não encontrado"}}
)
def excluir_personagem(
    id: int,
    session: Session = Depends(get_session)
):
    remover_usuario(id, session)

    return Response(status_code=status.HTTP_204_NO_CONTENT)
