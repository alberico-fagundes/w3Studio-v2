# Step 1 — Git, `.gitignore` e a estrutura do projeto

## 📚 Vocabulário
| Termo | Significado |
|---|---|
| **Repositório (repo)** | Pasta cujo histórico de mudanças é controlado pelo Git. |
| **Controle de versão** | Sistema que registra cada alteração dos arquivos, permitindo voltar no tempo e trabalhar em paralelo. |
| **Commit** | "Foto" do projeto num instante, com mensagem e autor. É um ponto de restauração. |
| **Branch** | Linha paralela de desenvolvimento (ramo). A principal costuma ser `main`. |
| **Versionar** | Colocar um arquivo sob o controle do Git. |
| **Raiz do projeto** | A pasta mais externa, onde fica o `.git`. |
| **Dependência** | Biblioteca de terceiros que o projeto usa. |
| **Segredo** | Senha, token ou chave que não pode ficar pública. |

## 📖 Teoria

### 1. O que é o Git e por que usá-lo
Sem controle de versão, você acaba com `projeto_final_v2_agora_vai.zip`. O Git resolve isso: ele guarda **todo o histórico**, e você pode ver quem mudou o quê, desfazer um erro e testar ideias em branches sem quebrar o código principal. É distribuído: cada cópia do repo tem o histórico completo.

### 2. O que o `git init` faz
Cria dentro da pasta um subdiretório oculto chamado **`.git`**. É ali que o Git guarda o banco de dados do histórico. Apagar a `.git` apaga o histórico (os arquivos do projeto continuam). Um repo é "só" uma pasta + essa `.git`.

### 3. Os três estados de um arquivo
```text
Working Directory  --git add-->  Staging Area  --git commit-->  Repositório
 (você edita)                    (preparado)                    (histórico)
```
O `git add` escolhe o que entra na próxima foto, e o `git commit` tira a foto. Esses dois comandos você usará bastante, mas não neste Step.

### 4. `.gitignore`: o que **não** versionar
É um arquivo de texto onde cada linha é um **padrão** de nome. O Git ignora o que casar. Regras da sintaxe:

| Padrão | Efeito |
|---|---|
| `segredo.txt` | ignora arquivos ou pastas com esse nome, em qualquer nível |
| `pasta/` | barra no fim: só **pastas** com esse nome, em qualquer nível |
| `/pasta` | barra no início: só na pasta onde está o `.gitignore` |
| `*.log` | `*` é curinga: qualquer nome terminando em `.log` |
| `# texto` | comentário |

Por que ignorar:
- **Segredos** (`.env`): se for para o GitHub, qualquer um acessa suas senhas. Mesmo apagando depois, o histórico guarda o valor.
- **Gerados e reproduzíveis**: `.venv/` (dependências Python), `node_modules/` (dependências JavaScript) e `__pycache__/` (cache de bytecode do Python). São grandes, mudam por máquina e podem ser recriados a partir de arquivos de dependências.

⚠️ **Pegadinha clássica:** o `.gitignore` **só afeta arquivos ainda não versionados**. Se um arquivo já foi commitado, ignorá-lo depois não o remove do histórico.

### 5. Por que `backend/` e `frontend/`
O servidor (Python) e a interface (JavaScript) têm linguagens, gerenciadores de dependências e ciclos de build diferentes. Separar em pastas evita misturar `.venv` com `node_modules`. Manter as duas no **mesmo repositório** se chama **monorepo**.

### 6. O `README.md`
Arquivo em **Markdown** (`#` título, `##` subtítulo, `**negrito**`, listas com `-`). O GitHub o exibe como página inicial do repo. É a "capa" do projeto: o que é e como rodar.

## 🔎 Exemplos (outro projeto, uma loja online)
```powershell
# Inicializar Git na pasta atual
git init

# Ver o estado dos arquivos
git status
```
```gitignore
# segredos
.env
# gerados
node_modules/
*.log
```
```markdown
# Minha Loja
API e site de uma loja de camisetas.
```

## 🎯 DYU — Do it Yourself (sua tarefa)
Na raiz `C:\Users\alber\Projects\w3Studio`:
1. Inicialize o repositório Git.
2. Crie as pastas `backend` e `frontend`.
3. Crie o `.gitignore` protegendo os segredos `.env`, o ambiente virtual `.venv`, `node_modules` e `__pycache__`. Escolha entre `node_modules` e `/node_modules` pensando em **onde** ela ficará (veja a tabela da teoria).
4. Crie o `README.md` com o título `w3Studio` e uma descrição de pelo menos 20 caracteres.

## ✅ Check your code
```powershell
python scripts/check_step.py 1
```

## 🤔 Revisão (autoavaliação, depois do DYU)
1. O que guarda a pasta `.git`?
2. Por que o `.gitignore` deve ser criado antes do primeiro commit?
3. `pasta/` e `/pasta` são iguais? Qual a diferença?
4. Por que `node_modules` não é versionado, se o projeto precisa dele?

<details><summary>Respostas</summary>

1. O banco de dados de todo o histórico do repositório.
2. Arquivo já commitado continua no histórico mesmo ignorado depois; um segredo commitado vaza.
3. Não. `pasta/` casa em qualquer nível; `/pasta` só na raiz do `.gitignore`.
4. É gerado e reproduzível: o `package.json` lista as dependências e o `npm install` recria a pasta.
</details>
