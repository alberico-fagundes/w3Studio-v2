# Step 5 — Primeiro teste automatizado (Pytest + TestClient)

## 📚 Vocabulário
| Termo | Significado |
|---|---|
| **Teste automatizado** | Código que verifica se outro código se comporta como esperado. |
| **`assert`** | Afirmação: se for falsa, o teste falha. |
| **Teste unitário** | Testa uma peça pequena isoladamente. |
| **Teste de integração** | Testa várias peças funcionando juntas. |
| **Regressão** | Algo que funcionava e quebrou após uma mudança. |
| **Fixture** | Preparação reutilizável para testes. |
| **Cliente de teste** | Simula um cliente HTTP chamando o app sem servidor real. |
| **Código de status** | Número da resposta HTTP: `200` ok, `404` não encontrado, `422` dados inválidos. |
| **Descoberta de testes** | O Pytest acha sozinho arquivos `test_*.py` e funções `test_*`. |

## 📖 Teoria

### 1. Por que testar
Testes são uma rede de segurança: quando você muda algo, eles acusam se quebrou o que já funcionava (**regressão**). Também documentam o comportamento esperado. Sem testes, cada mudança vira um risco.

### 2. O `assert`
```python
assert 2 + 2 == 4      # passa
assert 2 + 2 == 5      # levanta AssertionError → teste falha
```
Se a expressão for verdadeira, nada acontece. Se for falsa, o teste falha e o Pytest mostra os valores comparados.

### 3. Estrutura de um teste: Arrange, Act, Assert
1. **Arrange**: preparar (criar o cliente, os dados).
2. **Act**: executar a ação (chamar o endpoint).
3. **Assert**: verificar o resultado.

### 4. Convenções do Pytest
- Arquivos com nome `test_*.py`, em uma pasta `tests/`.
- Funções com nome `test_*`.
- Rode com `pytest` (`-q` para saída curta, `-v` para detalhada).

### 5. TestClient
O FastAPI oferece o `TestClient`, que chama o app **em memória**: sem Uvicorn, sem porta, sem rede. É rápido e confiável. Ele precisa do pacote `httpx`.
Principais partes de uma resposta:
- `resposta.status_code` é o código HTTP.
- `resposta.json()` é o corpo convertido para dicionário Python.

### 6. Importações e o `sys.path`
Para `from app.main import app` funcionar, o Pytest precisa rodar de dentro de `backend/`, onde `app` é encontrado.

### 7. Prova de que o teste presta
Um teste que **nunca falha** não prova nada. Quebre o código de propósito e veja o teste ficar vermelho; depois conserte e veja ficar verde. Esse ciclo é a base do TDD.

## 🔎 Exemplo (outro domínio)
```python
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_relogio():
    resposta = client.get("/relogio")                # Act
    assert resposta.status_code == 200               # Assert
    assert resposta.json() == {"hora": "12:00"}      # Assert
```
```powershell
pytest -q
```
Saída esperada: `1 passed`.

## 🎯 DYU — Do it Yourself (sua tarefa)
1. Instale `pytest` e `httpx` no `.venv`.
2. Crie `backend/tests/test_health.py`.
3. Escreva um teste cujo nome comece com `test_`, que chame o `GET /api/health` e verifique **dois** pontos: o status e o corpo da resposta.
4. Rode `pytest -q` de dentro de `backend/` e veja `1 passed`.
5. Quebre o endpoint de propósito (por exemplo, mude o valor devolvido), veja `1 failed`, leia a mensagem e conserte.

## ✅ Check your code
```powershell
cd backend
pytest -q
```

## 🤔 Revisão (autoavaliação, depois do DYU)
1. O que um `assert` falso provoca?
2. Qual a vantagem do TestClient sobre testar com o servidor no ar?
3. O que é uma regressão?
4. Por que o nome do arquivo e da função precisam começar com `test_`?
5. O que significa o status 200? E o 404?

<details><summary>Respostas</summary>

1. Um `AssertionError`, e o teste é marcado como falho.
2. É rápido e não depende de porta, de rede nem do servidor rodando.
3. Algo que funcionava e deixou de funcionar após uma alteração.
4. É a convenção que o Pytest usa para descobrir os testes automaticamente.
5. 200 = sucesso; 404 = recurso não encontrado.
</details>
