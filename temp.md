from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_relogio():
    resposta = client.get("/relogio")
    assert resposta.status_code == 200
    assert resposta.json() == {"hora": "12:00"}



    Crie a pasta backend/tests/ e, dentro dela, o arquivo test_health.py.
Baseado no exemplo acima, escreva uma função test_... que:
faça um client.get("/api/health");
use assert para conferir se o status_code é 200;
use assert para conferir se o .json() é {"status": "ok"}.
Rode pytest -q dentro de backend/ e veja 1 passed.