# Step 2

PostgreSQL é um banco de dados relacional. A versão nativa no Windows usa ~40 MB de RAM, contra 2–4 GB do Docker Desktop. Isso deixa a memória livre para o ComfyUI.

A aplicação deve acessar o banco com um usuário próprio e com poucos privilégios, nunca com o superusuário `postgres`.

Configurações e segredos locais ficam em um arquivo `.env`, que não vai para o Git. Um `.env.example` com valores fictícios documenta quais chaves existem e esse sim é versionado.

Uma URL de conexão tem esta forma:

```env
DATABASE_URL=postgresql+psycopg://usuario:senha@host:porta/banco
```

**Sua tarefa:**
- Instale o PostgreSQL 16 no Windows.
- Crie um usuário e um banco chamado `w3studio`, de propriedade desse usuário.
- Crie o `.env` com `DATABASE_URL`, `STUDIO_ENGINE_DIR` (apontando para `C:\Users\alber\animacao-studio`) e `COMFYUI_URL`.
- Crie o `.env.example` com as mesmas chaves e valores fictícios.

**Check your code:** conecte no banco com `psql` usando o novo usuário. O validador do Step 2 será liberado pelo mentor.

**Do You Understand?** Por que o `.env.example` vai para o Git e o `.env` não?
<details><summary>Resposta</summary>O exemplo documenta a configuração sem segredos. O `.env` real contém senhas.</details>
