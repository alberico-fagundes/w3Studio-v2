# Step 2 — PostgreSQL 16 e o arquivo `.env`

## 📚 Vocabulário
| Termo | Significado |
|---|---|
| **Banco de dados** | Sistema que guarda dados de forma organizada e persistente. |
| **Banco relacional** | Guarda dados em **tabelas** (linhas e colunas) ligadas entre si por chaves. |
| **SQL** | Linguagem para consultar e modificar bancos relacionais. |
| **Servidor de banco** | Programa que fica rodando e atende conexões (aqui, um serviço do Windows). |
| **Superusuário** | Conta com poder total (`postgres`). |
| **Privilégio mínimo** | Dar a cada conta só as permissões de que ela precisa. |
| **Variável de ambiente** | Configuração externa ao código, lida em tempo de execução. |
| **Host / porta** | Endereço da máquina (`localhost`) e "porta" do serviço (`5432`). |
| **Connection string / URL** | Texto que reúne tudo para conectar a um banco. |

## 📖 Teoria

### 1. Banco relacional
Imagine uma planilha por assunto: `projects`, `assets`, `episodes`. Cada **linha** é um registro e cada **coluna** é um campo. As tabelas se relacionam: um `episode` aponta para o `project` dele por uma **chave estrangeira** (FK). Garantir essas ligações é o que dá consistência. Isso é tema de prova de banco de dados.

### 2. Por que PostgreSQL
É um banco relacional gratuito, robusto e muito usado em produção, e tem tipos úteis como `jsonb` e `uuid` (que o projeto usa). Escolhemos a versão **nativa** no Windows porque consome ~40 MB de RAM; o Docker Desktop reservaria gigabytes que o ComfyUI precisa.

### 3. Servidor, cliente e porta
O Postgres é um **servidor**: um serviço do Windows que fica escutando na **porta 5432**. Qualquer **cliente** (o `psql`, o FastAPI, o DBeaver) conecta nessa porta com usuário e senha. É o modelo cliente-servidor.

### 4. Usuário da aplicação (privilégio mínimo)
Na instalação existe o superusuário `postgres`, que pode tudo. Se o seu app usa essa conta e alguém explora uma falha, o atacante controla todo o servidor. Por isso se cria **um usuário próprio** (por exemplo `w3`) e **um banco** de propriedade dele. Assim, o dano fica limitado a esse banco.

Comandos SQL relacionados (consulte a documentação para a sintaxe exata): `CREATE USER`, `CREATE DATABASE ... OWNER ...`.

### 5. O arquivo `.env`
Um arquivo de texto com linhas `CHAVE=valor`. Separar configuração do código permite usar valores diferentes em cada máquina sem mudar o código. Como contém segredos, fica **fora do Git**. O **`.env.example`** tem as mesmas chaves com valores falsos e **vai** para o Git, como documentação do que configurar.

### 6. A URL de conexão
```text
postgresql+psycopg://usuario:senha@host:porta/banco
 └─ dialeto+driver    └─credenciais └─ onde  └─qual banco
```
- `postgresql` é o tipo de banco e `psycopg` é o **driver** (biblioteca Python que fala com ele).
- Caracteres especiais na senha (`@`, `:`, `/`) quebram a URL; use senhas simples ou codificadas.

## 🔎 Exemplos (outro projeto)
```env
# .env (NÃO vai para o Git)
DATABASE_URL=postgresql+psycopg://loja:Senha123@localhost:5432/lojadb
```
```env
# .env.example (vai para o Git)
DATABASE_URL=postgresql+psycopg://usuario:senha@localhost:5432/nome_do_banco
```
```powershell
# Entrar no psql como um usuário e banco específicos
psql -U loja -h localhost -d lojadb
```

## 🎯 DYU — Do it Yourself (sua tarefa)
1. Confirme que o serviço `postgresql-x64-16` está rodando (ele já foi instalado).
2. Pelo `psql`, conectado como `postgres`, crie um usuário próprio e um banco `w3studio` de propriedade dele.
3. Crie o `.env` na raiz com `DATABASE_URL`, `STUDIO_ENGINE_DIR` (apontando para `C:\Users\alber\animacao-studio`) e `COMFYUI_URL` (endereço local do ComfyUI).
4. Crie o `.env.example` com as mesmas chaves e valores fictícios.
5. Confirme com `git status` que o `.env` **não** aparece como arquivo novo.

## ✅ Check your code
```powershell
psql -U <seu_usuario> -h localhost -d w3studio -c "select current_user;"
python scripts/check_step.py 2
```
*(o validador do Step 2 será criado pelo mentor ao chegar aqui)*

## 🤔 Revisão (autoavaliação, depois do DYU)
1. Qual a vantagem do modelo relacional com chaves estrangeiras?
2. Por que não usar o `postgres` na aplicação?
3. O que a porta 5432 identifica?
4. Por que o `.env.example` é versionado e o `.env` não?

<details><summary>Respostas</summary>

1. Garante consistência: não existe um episódio apontando para um projeto que não existe.
2. Princípio do privilégio mínimo: limita o estrago se a aplicação for comprometida.
3. O serviço PostgreSQL dentro da máquina; o host diz *qual máquina*, a porta diz *qual serviço*.
4. O exemplo documenta as chaves sem segredos; o `.env` real tem senhas.
</details>
