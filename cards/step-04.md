# Step 4 — Configuração com Pydantic Settings

## 📚 Vocabulário
| Termo | Significado |
|---|---|
| **Configuração** | Valores que mudam por ambiente (banco, caminhos, URLs), fora do código. |
| **Variável de ambiente** | Valor definido no sistema ou no `.env`, lido pelo programa ao iniciar. |
| **Classe** | Molde que agrupa dados e comportamentos. |
| **Atributo** | Variável que pertence a uma classe ou objeto. |
| **Herança** | Uma classe reaproveitar a outra: `class B(A)` faz B herdar de A. |
| **Validação** | Checar se um valor tem o tipo e o formato esperados. |
| **Exceção** | Erro que interrompe o programa (`ValidationError`, por exemplo). |
| **Falhar cedo (fail fast)** | Detectar o erro na inicialização, e não depois no meio do uso. |
| **Singleton (instância única)** | Criar um só objeto e reutilizá-lo em todo o código. |
| **Path** | Objeto do Python que representa um caminho de arquivo/pasta. |

## 📖 Teoria

### 1. Por que isolar a configuração
Espalhar `os.getenv("DATABASE_URL")` pelo código gera erros de digitação, falta de validação e valores em texto sem tipo. A boa prática é **um único lugar** que lê, valida e entrega a configuração.

### 2. Classes e atributos
```python
class Carro:
    cor: str = "preto"
    portas: int = 4
```
- `class` define o molde. `cor` e `portas` são **atributos**, com type hint e **valor padrão** depois do `=`.
- Um atributo **sem** padrão é **obrigatório**.
- Criar um objeto: `c = Carro()` e acessar: `c.cor`.

### 3. Herança
`class Config(BaseSettings):` significa "`Config` herda de `BaseSettings`": ganha todo o comportamento da classe-mãe (ler o `.env`, validar tipos) sem reescrever. É um conceito de orientação a objetos muito cobrado em prova.

### 4. Pydantic Settings
`BaseSettings` pega cada atributo da sua classe e procura uma variável de ambiente com o **mesmo nome** (sem diferenciar maiúsculas/minúsculas). Se o `.env` tiver `DATABASE_URL=...`, o atributo `database_url` é preenchido, e o valor é **convertido** para o tipo declarado (`"30"` vira `30` se for `int`).

A configuração da leitura vai em `model_config`, que recebe, por exemplo, o caminho do arquivo `.env`.

### 5. Falhar cedo
Se um atributo obrigatório não existir, a classe levanta um `ValidationError` ao ser criada, ou seja, no start do app. Isso é melhor que descobrir o erro só na primeira consulta ao banco.

### 6. Segredos com `SecretStr`
Um `str` comum aparece completo em `print` e em logs. `SecretStr` mostra `**********`; o valor real só sai com `.get_secret_value()`. Use para senhas e URLs com senha.

### 7. Caminhos com `Path`
`from pathlib import Path` representa caminhos de forma portável. `Path(__file__)` é o caminho do arquivo atual, e `.parent` sobe uma pasta. Isso permite achar o `.env` **independente de onde você rodou o comando**.

### 8. Instância única
Crie o objeto **uma vez** no fim do módulo (`settings = Settings()`) e o importe onde precisar. Assim a configuração é lida só uma vez e é igual em todo o app.

## 🔎 Exemplo (outro domínio)
```python
from pathlib import Path
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

RAIZ = Path(__file__).resolve().parent.parent  # sobe duas pastas


class ConfigLoja(BaseSettings):
    model_config = SettingsConfigDict(env_file=RAIZ / ".env", extra="ignore")

    chave_pagamento: SecretStr          # obrigatório e secreto
    pasta_fotos: Path                   # vira objeto Path
    timeout_s: int = 30                 # opcional, padrão 30


config = ConfigLoja()
print(config.timeout_s)         # 30
print(config.chave_pagamento)   # **********
```

## 🎯 DYU — Do it Yourself (sua tarefa)
1. Instale `pydantic-settings` no `.venv` do backend.
2. Crie `backend/app/core/config.py` (e um `__init__.py` na pasta `core`).
3. Declare uma classe de configurações, que herda de `BaseSettings`, com: a URL do banco (**segredo**), a pasta do motor (**caminho**) e a URL do ComfyUI (**texto, com valor padrão**).
4. Configure a classe para ler o `.env` **da raiz do projeto**, mesmo que você execute de outra pasta. Descubra quantos `.parent` precisa usar.
5. Crie a instância única `settings` no fim do arquivo.

## ✅ Check your code
```powershell
cd backend
python -c "from app.core.config import settings; print(settings)"
```
O banco **não** pode aparecer em texto puro. Depois, renomeie o `.env` por um instante: deve ocorrer `ValidationError`. Volte o nome.

## 🤔 Revisão (autoavaliação, depois do DYU)
1. O que é herança?
2. O que torna um atributo obrigatório?
3. Por que falhar cedo é bom?
4. Qual a vantagem do `SecretStr` sobre `str`?
5. Por que usar `Path(__file__)` em vez de um caminho escrito à mão?

<details><summary>Respostas</summary>

1. Uma classe reaproveitar atributos e métodos de outra.
2. Não ter valor padrão.
3. O erro aparece na inicialização, perto da causa, e não no meio do uso.
4. Mascara o valor em prints e logs.
5. O caminho funciona em qualquer máquina e pasta de execução.
</details>
