# Step 3 — Ambiente virtual, FastAPI e o primeiro endpoint

## 📚 Vocabulário
| Termo | Significado |
|---|---|
| **Interpretador** | O programa (`python.exe`) que lê e executa seu código Python. |
| **Ambiente virtual (venv)** | Cópia isolada do Python com suas próprias bibliotecas, só para um projeto. |
| **Pacote / biblioteca** | Código pronto de terceiros, instalado com `pip`. |
| **pip** | Gerenciador de pacotes do Python. |
| **API** | Interface pela qual um programa pede coisas a outro. |
| **HTTP** | Protocolo de comunicação da web (pedido e resposta). |
| **Requisição / resposta** | O pedido do cliente e o retorno do servidor. |
| **Método HTTP** | A intenção do pedido: GET (ler), POST (criar), PUT/PATCH (atualizar), DELETE (apagar). |
| **Caminho (path)** | A parte da URL depois do endereço, como `/api/health`. |
| **Endpoint / rota** | Método + caminho que o servidor atende. |
| **JSON** | Formato de texto para trocar dados: `{"chave": "valor"}`. |
| **Servidor web (Uvicorn)** | Programa que recebe requisições e as entrega ao seu app. |
| **Função** | Bloco de código com nome que pode ser executado e devolve um valor. |
| **Dicionário (`dict`)** | Coleção de pares chave→valor. |
| **Type hint** | Anotação do tipo de um valor (`int`, `str`, `dict[str, str]`...). |
| **Decorador** | `@algo` acima de uma função, que a registra ou modifica. |
| **Classe / instância** | Molde e o objeto criado a partir dele. |

## 📖 Teoria

### 1. Ambiente virtual
O `pip install` instala no Python que estiver ativo. Se for o global, todos os seus projetos dividem as mesmas versões e acabam em conflito. O **venv** cria uma pasta (`.venv`) com um Python próprio. Após **ativar** (`Activate.ps1`), `python` e `pip` passam a apontar para ele. O prompt mostra `(.venv)`.
Crie-o **dentro de `backend/`**, porque as dependências do back são só do back.

### 2. Como a web funciona (cliente e servidor)
1. O cliente (navegador, front, `curl`) envia uma **requisição HTTP**: método + caminho (+ dados).
2. O servidor processa e devolve uma **resposta**: um **código de status** (`200` = ok, `404` = não achou, `500` = erro do servidor) e um corpo, em geral JSON.

Digitar uma URL no navegador é sempre um **GET**.

### 3. O que é uma API e o que é REST
API é o "cardápio" de operações que um sistema oferece. Em uma API **REST**, cada operação é um método HTTP sobre um caminho: `GET /api/projects` lista, `POST /api/projects` cria. O prefixo `/api` separa a API das páginas do front.

### 4. FastAPI e Uvicorn
- **FastAPI** é o framework: facilita declarar rotas, validar dados e gerar documentação.
- **Uvicorn** é o servidor que fica escutando numa porta e chama o seu app. O FastAPI sozinho não escuta nada.
- A documentação interativa (**Swagger**) aparece sozinha em `/docs`.

### 5. Funções
```python
def somar(a: int, b: int) -> int:
    return a + b
```
`def` define, `somar` é o nome, `(a, b)` são **parâmetros** (entradas), o bloco indentado é o **corpo**, e `return` devolve o resultado. A indentação (4 espaços) faz parte da sintaxe.

### 6. Dicionários
```python
pessoa = {"nome": "Ana", "idade": 30}
pessoa["nome"]  # "Ana"
```
Chaves entre `{}`, pares `chave: valor` separados por vírgula. Quando o FastAPI devolve um dicionário, ele o converte em JSON.

### 7. Type hints
`n: int` diz "o parâmetro `n` é inteiro" e `-> int` diz "a função devolve um inteiro". O Python não os obriga, mas o **FastAPI os usa** para validar e documentar. Em `dict[str, str]`, o primeiro tipo é o da chave e o segundo é o do valor.

### 8. Decorador
```python
@app.get("/relogio")
def relogio(): ...
```
Lê-se: "registre a função abaixo no objeto `app` para atender **GET** em `/relogio`". Sem o decorador, a função existe, mas não vira rota.

### 9. Importar e instanciar
`from fastapi import FastAPI` traz a classe. `app = FastAPI()` cria uma **instância** e a guarda na variável `app`. O Uvicorn procura essa variável: em `uvicorn app.main:app`, `app.main` é o arquivo `app/main.py` e `:app` é o nome da variável.

## 🔎 Exemplos (outro domínio)
```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/relogio")
def relogio() -> dict[str, str]:
    return {"hora": "12:00"}


@app.get("/soma-exemplo")
def soma_exemplo() -> dict[str, int]:
    return {"resultado": 2 + 3}
```
Note no segundo: o dicionário agora tem valor inteiro, então o tipo muda para `dict[str, int]`.

Subir o servidor (de dentro de `backend/`, venv ativo):
```powershell
uvicorn modulo.arquivo:app --reload
```
`--reload` reinicia o servidor ao salvar arquivos (só para desenvolvimento).

## 🎯 DYU — Do it Yourself (sua tarefa)
Em `backend/`:
1. Crie e ative o ambiente virtual `.venv` (confirme o `(.venv)` no prompt e o interpretador no VS Code).
2. Instale `fastapi` e `uvicorn[standard]` nele.
3. Crie a pasta `app` com um `__init__.py` vazio e o `main.py`.
4. No `main.py`: importe a classe, crie a instância `app`, e declare um endpoint **GET** no caminho `/api/health`, com função e type hint de retorno apropriados, que devolva o dicionário com a chave `status` e o valor `ok`.
5. Suba o servidor, abra `/docs`, e execute o endpoint por lá (*Try it out*).

## ✅ Check your code
Abra `http://127.0.0.1:8000/api/health`. Deve aparecer `{"status":"ok"}`.

## 🤔 Revisão (autoavaliação, depois do DYU)
1. Qual a função de um ambiente virtual?
2. Qual a diferença entre FastAPI e Uvicorn?
3. O que significa `-> dict[str, str]`?
4. O que acontece se você remover a linha do decorador?
5. O que é um endpoint?
6. O que `uvicorn app.main:app` quer dizer em cada parte?

<details><summary>Respostas</summary>

1. Isolar as dependências de cada projeto.
2. FastAPI é o framework que define as rotas; Uvicorn é o servidor que recebe as requisições e chama o app.
3. A função devolve um dicionário com chaves de texto e valores de texto.
4. A função continua existindo, mas não vira rota: a URL devolve 404.
5. A combinação de método HTTP e caminho que o servidor atende.
6. Módulo `app/main.py`, `:`, e a variável `app` dentro dele.
</details>
