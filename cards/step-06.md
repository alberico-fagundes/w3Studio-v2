# Step 6 — Conexão PostgreSQL com SQLAlchemy 2.0 (`database.py`)

> Módulo 1 • PostgreSQL Real, SQLAlchemy 2.0 & Alembic

## 📚 Vocabulário
| Termo | Significado |
|---|---|
| **ORM** (*Object-Relational Mapping*) | Ponte que traduz **classes Python** em **tabelas SQL** e **objetos** em **linhas**, evitando escrever SQL manual para tudo. |
| **Driver de banco (`psycopg`)** | Biblioteca de baixo nível que sabe "falar" o protocolo de rede do PostgreSQL. |
| **Engine (`create_engine`)** | Objeto central do SQLAlchemy que guarda a configuração de conexão e gerencia um **pool** (conjunto) de conexões reutilizáveis com o banco. |
| **Pool de conexões** | Conjunto de conexões já abertas e reaproveitadas entre requisições (abrir/fechar conexão do zero toda hora é lento). |
| **Sessão (`Session`)** | Conversa temporária com o banco usada para 1 requisição (ler, inserir, atualizar e fechar no fim). |
| **`sessionmaker`** | Fábrica que cria sessões novas sempre com as mesmas configurações (`SessionLocal`). |
| **`DeclarativeBase`** | Classe-mãe da qual todos os nossos models (tabelas) vão herdar a partir do Step 8. |
| **Generator (`yield`)** | Função Python que "entrega" um valor e **pausa**, retomando o resto do código quando quem a chamou terminar. |
| **`try / finally`** | Bloco que garante que o código dentro do `finally` **sempre** roda — mesmo que aconteça um erro! Ideal para fechar conexões. |
| **Injeção de Dependência** | Padrão em que o FastAPI chama `get_db()` por você e entrega uma sessão pronta para cada rota, fechando-a automaticamente depois. |

## 📖 Teoria

### 1. Onde o SQLAlchemy entra na arquitetura?
No Step 2 você falou com o Postgres usando `psql`. Agora o **Python (FastAPI)** precisa falar com o Postgres. A pilha fica assim:
```text
FastAPI (suas rotas)  →  SQLAlchemy 2.0 (ORM)  →  psycopg (driver)  →  PostgreSQL 16
```
- **`sqlalchemy`** é o ORM.
- **`psycopg[binary]`** é o driver v3 do PostgreSQL (repare que na sua `DATABASE_URL` já escrevemos `postgresql+psycopg://` por causa dele!).

### 2. Engine vs Sessão (cai muito em entrevista e prova!)
- **`engine`** é criada **uma única vez** quando o app sobe. Ela gerencia o **pool de conexões** com o PostgreSQL.
- **`Session`** (criada pela fábrica `SessionLocal`) é criada **uma por requisição HTTP** e fechada logo depois. Nunca compartilhe a mesma `Session` entre dois usuários ao mesmo tempo!

### 3. `Base(DeclarativeBase)`
No SQLAlchemy 2.0, toda tabela futura (`Tenant`, `Project`, `Asset`...) será uma classe Python que herda de `Base`. Definimos `class Base(DeclarativeBase): pass` num único lugar (`database.py`) para que o Alembic (Step 7) encontre todas as tabelas juntas.

### 4. Por que `yield` + `try / finally` no `get_db()`?
Imagine que uma rota pede uma sessão do banco e, no meio do caminho, acontece um erro. Se ninguém fechar a sessão, o banco vai ficando com conexões "presas" até travar!

O `yield` dentro de um `try / finally` resolve isso de forma elegante:
```python
def get_db():
    db = SessionLocal()   # 1. abre uma sessão nova
    try:
        yield db          # 2. entrega a sessão para a rota usar e PAUSA aqui
    finally:
        db.close()        # 3. SEMPRE fecha a sessão quando a rota termina (com sucesso ou erro!)
```

### 5. Lendo o segredo da `DATABASE_URL`
Lembra do Step 4? `settings.DATABASE_URL` é um `SecretStr` (para não vazar em logs). Para passar o texto real ao `create_engine(...)`, usamos `.get_secret_value()`.

## 🔎 Exemplo (outro domínio — sistema de biblioteca)
```python
from collections.abc import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import config_biblioteca

engine = create_engine(
    config_biblioteca.URL_BANCO.get_secret_value(),
    pool_pre_ping=True,  # testa se a conexão ainda está viva antes de usar
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    pass


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

## 🎯 DYU — Do it Yourself (em micro-passos)

1. **Instalar SQLAlchemy 2.0 + driver `psycopg`** (em `backend/`, com `(.venv)` ativo):
   ```powershell
   pip install sqlalchemy "psycopg[binary]"
   ```
2. **Criar `backend/app/core/database.py`** com as 4 peças do exemplo, adaptadas para o seu `settings` (de `app.core.config`):
   - `engine = create_engine(...)` usando `settings.DATABASE_URL.get_secret_value()` e `pool_pre_ping=True`.
   - `SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)`.
   - `class Base(DeclarativeBase): pass`.
   - Função `get_db()` com `try / yield db / finally: db.close()`.
3. **Testar uma consulta real (`SELECT 1`)** no PostgreSQL usando sua `engine`!

## ✅ Check your code
```powershell
python scripts/check_step.py 6
```
*(O validador do Step 6 será liberado assim que você concluir!)*

## 🤔 Revisão (autoavaliação, depois do DYU)
1. Qual a diferença entre `engine` e `Session`?
2. Por que `get_db()` usa `yield` + `try / finally` em vez de `return`?
3. Para que serve `pool_pre_ping=True`?
4. Por que precisamos chamar `.get_secret_value()` na `DATABASE_URL`?

<details><summary>Respostas</summary>

1. `engine` é única no app e gerencia o pool de conexões; `Session` é criada e fechada a cada requisição.
2. Para garantir que `db.close()` sempre execute depois que a rota terminar, mesmo em caso de erro, evitando vazamento de conexões.
3. Verifica se uma conexão do pool ainda está ativa antes de usá-la, evitando erros caso o banco tenha reiniciado ou derrubado conexões ociosas.
4. Porque `DATABASE_URL` é um `SecretStr` (mascarado por segurança), e o `create_engine` precisa da string real de conexão.
</details>
