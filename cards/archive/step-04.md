# Step 4

`pydantic-settings` lê variáveis de ambiente e do arquivo `.env`, converte os tipos e falha na inicialização se algo obrigatório faltar. Isso é melhor do que descobrir o erro na primeira consulta.

Para segredos, use o tipo `SecretStr`. Ele aparece mascarado em `print` e em logs, e só revela o valor com `.get_secret_value()`.

Exemplo, com outro domínio:

```python
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Config(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    token_pagamento: SecretStr
    timeout_s: int = 30

config = Config()
```

**Sua tarefa:** crie `backend/app/core/config.py`:
- Defina uma classe de configurações com `DATABASE_URL` (segredo), `STUDIO_ENGINE_DIR` (caminho) e `COMFYUI_URL` (texto, com valor padrão).
- Faça o caminho do `.env` funcionar mesmo rodando o código de outra pasta.
- Exponha uma única instância `settings`.

**Check your code:** importe `settings` no Python e dê `print`. O `DATABASE_URL` não pode aparecer em texto puro.

**Do You Understand?** O que acontece se `DATABASE_URL` não existir no `.env`?
<details><summary>Resposta</summary>Ocorre um `ValidationError` na inicialização do app.</details>
