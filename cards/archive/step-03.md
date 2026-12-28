# Step 3

Um ambiente virtual (`venv`) isola as dependências de um projeto Python das de outros projetos. Você o cria com `python -m venv <pasta>` e o ativa com o script dentro de `Scripts/`.

FastAPI cria APIs a partir de funções Python. O decorador define o método e o caminho, e o type hint define o formato da resposta. O Uvicorn é o servidor que executa o app e o FastAPI gera sozinho a documentação interativa em `/docs`.

Exemplo, com outro domínio:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/relogio")
def relogio() -> dict[str, str]:
    return {"hora": "12:00"}
```

Esse arquivo seria iniciado com `uvicorn modulo:app --reload`.

**Sua tarefa:** em `backend/`:
- Crie e ative um ambiente virtual chamado `.venv`.
- Instale `fastapi` e `uvicorn[standard]`.
- Crie `app/main.py` com um endpoint `GET /api/health` que devolva `{"status": "ok"}`.
- Suba o servidor e teste o endpoint pelo `/docs`.

**Check your code:** abra `http://127.0.0.1:8000/api/health` no navegador.

**Do You Understand?** O que o `--reload` faz?
<details><summary>Resposta</summary>Reinicia o servidor ao salvar arquivos. Serve só para desenvolvimento.</details>
