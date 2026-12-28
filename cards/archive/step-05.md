# Step 5

Pytest descobre funções cujo nome começa com `test_` e usa `assert` simples. O `TestClient` do FastAPI chama o app em memória, sem precisar de servidor nem de porta.

Um teste verifica um comportamento esperado. Se alguém quebrar esse comportamento depois, o teste falha e avisa.

Exemplo, com outro domínio:

```python
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_relogio():
    resposta = client.get("/relogio")
    assert resposta.status_code == 200
    assert resposta.json() == {"hora": "12:00"}
```

**Sua tarefa:**
- Instale `pytest` e `httpx` no `.venv`.
- Crie `backend/tests/test_health.py` com um teste de `GET /api/health`, verificando o status e o corpo da resposta.
- Rode o `pytest` dentro de `backend/`.
- Quebre o endpoint de propósito, veja o teste falhar e depois conserte.

**Check your code:** `pytest -q` deve mostrar `1 passed`.

**Do You Understand?** Por que quebrar o código de propósito?
<details><summary>Resposta</summary>Para provar que o teste detecta falhas. Um teste que nunca falha não garante nada.</details>
