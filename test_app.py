from app import app


def test_health():
    with app.test_client() as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"
    assert response.get_json()["aluno_id"] == "aluno-0003"


def test_put_sem_nome_retorna_400():
    with app.test_client() as client:
        response = client.put("/itens/1", json={})

    assert response.status_code == 400
    assert response.get_json()["erro"] == "campo 'nome' obrigatorio"
