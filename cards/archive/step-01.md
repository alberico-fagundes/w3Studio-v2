# Step 1

Git é um sistema de controle de versão. Ele guarda o histórico do projeto em uma pasta oculta chamada `.git`, e cada commit é um ponto de restauração.

O arquivo `.gitignore` lista, uma regra por linha, o que o Git deve ignorar. Linhas que começam com `#` são comentários. Uma barra no final (`pasta/`) indica uma pasta.

Aqui vai um exemplo para um projeto de blog:

```gitignore
# segredos
.env.local
# gerados automaticamente
dist/
```

Projetos full-stack costumam separar o servidor e a interface em duas pastas, cada uma com suas dependências.

**Sua tarefa:** na raiz de `C:\Users\alber\Projects\w3Studio`:
- Inicialize um repositório Git.
- Crie as pastas `backend` e `frontend`.
- Crie um `.gitignore` que proteja segredos `.env`, o ambiente virtual `.venv`, `node_modules` e `__pycache__`.
- Crie um `README.md` com o título `w3Studio` e uma descrição de pelo menos 20 caracteres.

**Check your code:** `python scripts/check_step.py 1`

**Do You Understand?** Por que o `.gitignore` deve existir *antes* do primeiro commit?
<details><summary>Resposta</summary>Arquivo já commitado continua no histórico mesmo depois de ser ignorado, então um segredo commitado antes fica exposto.</details>
