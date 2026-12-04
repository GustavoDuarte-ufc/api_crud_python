
import pytest


# ==========================================
# FIXTURES
# ==========================================

@pytest.fixture
def dados():
    return {
        "nome": "Ned Stark",
        "casa": "Stark",
        "titulo": "Lorde de Winterfell",
        "idade": 41,
        "vivo": True
    }


@pytest.fixture
def personagem_id(client, dados):
    response = client.post("/personagens", json=dados)

    assert response.status_code == 201

    return response.json()["id"]


# ==========================================
# POST - CADASTRAR PERSONAGEM
# ==========================================

def test_cadastrar_personagem(client, dados):

    response = client.post("/personagens", json=dados)

    assert response.status_code == 201

    resultado = response.json()

    assert resultado["id"] is not None
    assert resultado["nome"] == dados["nome"]
    assert resultado["casa"] == dados["casa"]
    assert resultado["titulo"] == dados["titulo"]
    assert resultado["idade"] == dados["idade"]
    assert resultado["vivo"] == dados["vivo"]


# ==========================================
# GET - LISTAR PERSONAGENS
# ==========================================

def test_listar_personagens(client, personagem_id):

    response = client.get("/personagens")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["id"] == personagem_id


def test_listar_personagens_banco_vazio(client):

    response = client.get("/personagens")

    assert response.status_code == 200
    assert response.json() == []


# ==========================================
# GET - BUSCAR PERSONAGEM POR ID
# ==========================================

def test_buscar_personagem_por_id(client, personagem_id):

    response = client.get(
        f"/personagens/{personagem_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == personagem_id
    assert response.json()["nome"] == "Ned Stark"


def test_buscar_personagem_inexistente(client):

    response = client.get("/personagens/999")

    assert response.status_code == 404
    assert response.json()["detail"] == (
        "Personagem não encontrado."
    )


# ==========================================
# PUT - MODIFICAR PERSONAGEM
# ==========================================

def test_modificar_personagem(client, personagem_id, dados):

    dados_atualizados = {
        **dados,
        "titulo": "Mão do Rei",
        "idade": 42
    }

    response = client.put(
        f"/personagens/{personagem_id}",
        json=dados_atualizados
    )

    assert response.status_code == 200

    resultado = response.json()

    assert resultado["id"] == personagem_id
    assert resultado["titulo"] == "Mão do Rei"
    assert resultado["idade"] == 42

    # Verifica se as alterações foram salvas no banco
    consulta = client.get(
        f"/personagens/{personagem_id}"
    )

    assert consulta.status_code == 200
    assert consulta.json()["titulo"] == "Mão do Rei"
    assert consulta.json()["idade"] == 42


def test_modificar_personagem_inexistente(client, dados):

    response = client.put(
        "/personagens/999",
        json=dados
    )

    assert response.status_code == 404
    assert response.json()["detail"] == (
        "Personagem não encontrado."
    )


def test_modificar_personagem_dados_invalidos(
    client,
    personagem_id,
    dados
):

    dados["idade"] = -10

    response = client.put(
        f"/personagens/{personagem_id}",
        json=dados
    )

    assert response.status_code == 422

    # Confirma que os dados originais não foram alterados
    consulta = client.get(
        f"/personagens/{personagem_id}"
    )

    assert consulta.status_code == 200
    assert consulta.json()["idade"] == 41


# ==========================================
# DELETE - REMOVER PERSONAGEM
# ==========================================

def test_remover_personagem(client, personagem_id):

    response = client.delete(
        f"/personagens/{personagem_id}"
    )

    assert response.status_code == 204
    assert response.content == b""

    # Verifica se o personagem foi removido do banco
    consulta = client.get(
        f"/personagens/{personagem_id}"
    )

    assert consulta.status_code == 404


def test_remover_personagem_inexistente(client):

    response = client.delete("/personagens/999")

    assert response.status_code == 404
    assert response.json()["detail"] == (
        "Personagem não encontrado."
    )


# ==========================================
# VALIDAÇÕES - CAMPOS OBRIGATÓRIOS
# ==========================================

@pytest.mark.parametrize(
    "campo",
    ["nome", "casa"]
)
def test_campos_obrigatorios(client, dados, campo):

    dados.pop(campo)

    response = client.post(
        "/personagens",
        json=dados
    )

    assert response.status_code == 422


# ==========================================
# VALIDAÇÕES - DADOS INVÁLIDOS
# ==========================================

@pytest.mark.parametrize(
    "campo, valor",
    [
        ("nome", ""),
        ("nome", "   "),
        ("casa", ""),
        ("casa", "   "),
        ("idade", -1),
        ("idade", "texto"),
        ("vivo", "invalido")
    ]
)
def test_dados_invalidos(client, dados, campo, valor):

    dados[campo] = valor

    response = client.post(
        "/personagens",
        json=dados
    )

    assert response.status_code == 422


def test_idade_zero(client, dados):

    dados["idade"] = 0

    response = client.post(
        "/personagens",
        json=dados
    )

    assert response.status_code == 201
    assert response.json()["idade"] == 0


# ==========================================
# PERSISTÊNCIA DOS DADOS
# ==========================================

def test_persistencia_personagem(client, dados):

    response = client.post(
        "/personagens",
        json=dados
    )

    assert response.status_code == 201

    personagem_id = response.json()["id"]

    consulta = client.get(
        f"/personagens/{personagem_id}"
    )

    assert consulta.status_code == 200

    resultado = consulta.json()

    assert resultado["id"] == personagem_id
    assert resultado["nome"] == dados["nome"]
    assert resultado["casa"] == dados["casa"]
    assert resultado["titulo"] == dados["titulo"]
    assert resultado["idade"] == dados["idade"]
    assert resultado["vivo"] == dados["vivo"]
