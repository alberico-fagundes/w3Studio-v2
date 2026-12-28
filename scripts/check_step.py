"""Validador automático estilo freeCodeCamp ('Check your code') para o currículo w3Studio."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent


def _print_result(passed: bool, label: str, hint: str = "") -> bool:
    icon = "[PASS]" if passed else "[FAIL]"
    print(f"  {icon} {label}")
    if not passed and hint:
        print(f"         Dica: {hint}")
    return passed


def check_step_1() -> bool:
    print("\n=== w3Studio — Validando Step 1 (Estrutura, Git e .gitignore) ===")
    checks: list[bool] = []

    checks.append(
        _print_result(
            (ROOT / ".git").is_dir(),
            "Repositório Git inicializado (.git/)",
            "Rode `git init` dentro de C:\\Users\\alber\\Projects\\w3Studio",
        )
    )
    checks.append(
        _print_result(
            (ROOT / "backend").is_dir(),
            "Pasta backend/ criada",
            "Crie a pasta `backend` na raiz do w3Studio",
        )
    )
    checks.append(
        _print_result(
            (ROOT / "frontend").is_dir(),
            "Pasta frontend/ criada",
            "Crie a pasta `frontend` na raiz do w3Studio",
        )
    )

    gi = ROOT / ".gitignore"
    gi_text = gi.read_text(encoding="utf-8", errors="replace") if gi.is_file() else ""
    gi_lines = [ln.strip() for ln in gi_text.splitlines() if ln.strip() and not ln.strip().startswith("#")]

    checks.append(
        _print_result(
            gi.is_file(),
            "Arquivo .gitignore criado na raiz",
            "Crie o arquivo `.gitignore` na raiz do w3Studio",
        )
    )
    for pattern_label, aliases in (
        (".env", {".env"}),
        (".venv/", {".venv", ".venv/", "venv", "venv/"}),
        ("node_modules/", {"node_modules", "node_modules/"}),
        ("__pycache__/", {"__pycache__", "__pycache__/"}),
    ):
        found = any(ln in aliases for ln in gi_lines)
        checks.append(
            _print_result(
                found,
                f".gitignore protege `{pattern_label}`",
                f"Adicione uma linha `{pattern_label}` no arquivo .gitignore",
            )
        )

    readme = ROOT / "README.md"
    readme_text = readme.read_text(encoding="utf-8", errors="replace") if readme.is_file() else ""
    checks.append(
        _print_result(
            readme.is_file() and "w3studio" in readme_text.lower() and len(readme_text.strip()) >= 20,
            "Arquivo README.md criado com título/descrição do w3Studio",
            "Crie `README.md` na raiz contendo `w3Studio` e uma breve descrição do projeto",
        )
    )

    ok = all(checks)
    print("\n" + ("PARABÉNS! Step 1 aprovado — você já pode avançar para o Step 2!" if ok else "Quase lá! Corrija os itens [FAIL] acima e rode novamente."))
    return ok


def _parse_env_file(path: Path) -> dict[str, str]:
    data: dict[str, str] = {}
    if not path.is_file():
        return data
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        data[k.strip()] = v.strip()
    return data


def _find_psql() -> str | None:
    found = shutil.which("psql")
    if found:
        return found
    default_win = Path(r"C:\Program Files\PostgreSQL\16\bin\psql.exe")
    return str(default_win) if default_win.is_file() else None


def check_step_2() -> bool:
    print("\n=== w3Studio — Validando Step 2 (PostgreSQL 16 + .env + .env.example) ===")
    checks: list[bool] = []

    env_path = ROOT / ".env"
    example_path = ROOT / ".env.example"
    env_vars = _parse_env_file(env_path)
    example_vars = _parse_env_file(example_path)

    checks.append(
        _print_result(
            env_path.is_file(),
            "Arquivo .env existe na raiz",
            "Crie o arquivo `.env` na raiz do w3Studio",
        )
    )
    checks.append(
        _print_result(
            example_path.is_file(),
            "Arquivo .env.example existe na raiz",
            "Crie `.env.example` na raiz com as mesmas chaves do `.env` e valores fictícios",
        )
    )

    required_keys = ("DATABASE_URL", "STUDIO_ENGINE_DIR", "COMFYUI_URL")
    for key in required_keys:
        checks.append(
            _print_result(
                bool(env_vars.get(key)),
                f".env define `{key}` com valor preenchido",
                f"Preencha `{key}=...` no arquivo `.env`",
            )
        )
        checks.append(
            _print_result(
                key in example_vars,
                f".env.example documenta a chave `{key}`",
                f"Adicione `{key}=...` (valor fictício) no arquivo `.env.example`",
            )
        )

    db_url = env_vars.get("DATABASE_URL", "")
    example_db_url = example_vars.get("DATABASE_URL", "")

    checks.append(
        _print_result(
            db_url.startswith("postgresql+psycopg://"),
            "DATABASE_URL usa o dialeto `postgresql+psycopg://`",
            "Formato esperado: postgresql+psycopg://usuario:senha@localhost:5432/nome_do_banco",
        )
    )

    parsed = urlparse(db_url.replace("postgresql+psycopg://", "postgresql://", 1)) if db_url else None
    db_user = parsed.username if parsed else None
    db_pass = parsed.password if parsed else None
    db_host = parsed.hostname or "localhost" if parsed else "localhost"
    db_port = str(parsed.port or 5432) if parsed else "5432"
    db_name = parsed.path.lstrip("/") if parsed else ""

    checks.append(
        _print_result(
            bool(db_user) and db_user.lower() != "postgres",
            "DATABASE_URL usa um usuário próprio (não o superusuário `postgres`)",
            "Troque o usuário da DATABASE_URL para o usuário próprio que você criou no psql",
        )
    )

    checks.append(
        _print_result(
            bool(db_pass) and example_db_url != db_url and (db_pass not in example_db_url),
            ".env.example NÃO contém a senha real do .env",
            "Coloque valores fictícios (ex: usuario:senha) no `.env.example`",
        )
    )

    psql_bin = _find_psql()
    connected = False
    if psql_bin and db_user and db_pass and db_name:
        sub_env = os.environ.copy()
        sub_env["PGPASSWORD"] = db_pass
        try:
            res = subprocess.run(
                [psql_bin, "-U", db_user, "-h", db_host, "-p", db_port, "-d", db_name, "-tAc", "SELECT 1;"],
                env=sub_env,
                capture_output=True,
                text=True,
                timeout=10,
            )
            connected = res.returncode == 0 and res.stdout.strip() == "1"
        except Exception:
            connected = False

    checks.append(
        _print_result(
            connected,
            f"Conexão real no PostgreSQL 16 funcionando (usuário `{db_user or '?'}`, banco `{db_name or '?'}`)",
            "Confira se usuário, senha e nome do banco no `.env` batem exatamente com o que você criou no psql",
        )
    )

    ok = all(checks)
    print("\n" + ("PARABÉNS! Step 2 aprovado — você já pode avançar para o Step 3!" if ok else "Quase lá! Corrija os itens [FAIL] acima e rode novamente."))
    return ok


def check_step_3() -> bool:
    print("\n=== w3Studio — Validando Step 3 (venv, FastAPI + Uvicorn e GET /api/health) ===")
    checks: list[bool] = []

    venv_py = ROOT / "backend" / ".venv" / "Scripts" / "python.exe"
    checks.append(
        _print_result(
            venv_py.is_file(),
            "Ambiente virtual Python criado em backend/.venv",
            "Rode `python -m venv .venv` dentro da pasta `backend/`",
        )
    )

    main_py = ROOT / "backend" / "app" / "main.py"
    checks.append(
        _print_result(
            main_py.is_file(),
            "Arquivo backend/app/main.py existe",
            "Crie o arquivo `backend/app/main.py`",
        )
    )

    if venv_py.is_file():
        probe_code = (
            "import json, importlib.util\n"
            "res = {\n"
            "  'fastapi': importlib.util.find_spec('fastapi') is not None,\n"
            "  'uvicorn': importlib.util.find_spec('uvicorn') is not None,\n"
            "  'has_app': False,\n"
            "  'has_health_route': False,\n"
            "  'health_body': None,\n"
            "}\n"
            "try:\n"
            "  from app.main import app\n"
            "  from fastapi import FastAPI\n"
            "  res['has_app'] = isinstance(app, FastAPI)\n"
            "  for r in getattr(app, 'routes', []):\n"
            "    if getattr(r, 'path', None) == '/api/health' and 'GET' in getattr(r, 'methods', set()):\n"
            "      res['has_health_route'] = True\n"
            "      res['health_body'] = r.endpoint()\n"
            "except Exception as e:\n"
            "  res['error'] = str(e)\n"
            "print(json.dumps(res))\n"
        )
        proc = subprocess.run(
            [str(venv_py), "-c", probe_code],
            cwd=str(ROOT / "backend"),
            capture_output=True,
            text=True,
            timeout=15,
        )
        import json as _json

        info: dict = {}
        if proc.returncode == 0 and proc.stdout.strip():
            try:
                info = _json.loads(proc.stdout.strip().splitlines()[-1])
            except Exception:
                info = {}

        checks.append(
            _print_result(
                bool(info.get("fastapi")),
                "Pacote `fastapi` instalado no backend/.venv",
                "Ative o venv em `backend/` e rode `pip install fastapi \"uvicorn[standard]\"`",
            )
        )
        checks.append(
            _print_result(
                bool(info.get("uvicorn")),
                "Pacote `uvicorn` instalado no backend/.venv",
                "Ative o venv em `backend/` e rode `pip install \"uvicorn[standard]\"`",
            )
        )
        checks.append(
            _print_result(
                bool(info.get("has_app")),
                "`app` em backend/app/main.py é uma instância de FastAPI()",
                "Verifique se escreveu `app = FastAPI()` (com parênteses)",
            )
        )
        checks.append(
            _print_result(
                bool(info.get("has_health_route")),
                "Rota `GET /api/health` registrada no app",
                "Adicione `@app.get(\"/api/health\")` acima da sua função de health",
            )
        )
        checks.append(
            _print_result(
                info.get("health_body") == {"status": "ok"},
                "Endpoint `/api/health` retorna `{\"status\": \"ok\"}`",
                "Faça a função de `/api/health` retornar `{\"status\": \"ok\"}`",
            )
        )

    ok = all(checks)
    print("\n" + ("PARABÉNS! Step 3 aprovado — você já pode avançar para o Step 4!" if ok else "Quase lá! Corrija os itens [FAIL] acima e rode novamente."))
    return ok


def check_step_4() -> bool:
    print("\n=== w3Studio — Validando Step 4 (Pydantic Settings em backend/app/core/config.py) ===")
    checks: list[bool] = []

    venv_py = ROOT / "backend" / ".venv" / "Scripts" / "python.exe"
    config_py = ROOT / "backend" / "app" / "core" / "config.py"

    checks.append(
        _print_result(
            config_py.is_file(),
            "Arquivo backend/app/core/config.py existe",
            "Crie o arquivo `backend/app/core/config.py`",
        )
    )

    if venv_py.is_file() and config_py.is_file():
        probe_code = (
            "import json, importlib.util\n"
            "from pathlib import Path\n"
            "res = {\n"
            "  'pydantic_settings': importlib.util.find_spec('pydantic_settings') is not None,\n"
            "  'imported': False,\n"
            "  'is_base_settings': False,\n"
            "  'db_is_secret': False,\n"
            "  'secret_masked': False,\n"
            "  'engine_is_path': False,\n"
            "  'comfy_is_str': False,\n"
            "  'comfy_has_default': False,\n"
            "  'error': None,\n"
            "}\n"
            "try:\n"
            "  from pydantic import SecretStr\n"
            "  from pydantic_settings import BaseSettings\n"
            "  from app.core.config import settings\n"
            "  res['imported'] = True\n"
            "  res['is_base_settings'] = isinstance(settings, BaseSettings)\n"
            "  db_val = getattr(settings, 'DATABASE_URL', getattr(settings, 'database_url', None))\n"
            "  eng_val = getattr(settings, 'STUDIO_ENGINE_DIR', getattr(settings, 'studio_engine_dir', None))\n"
            "  comfy_val = getattr(settings, 'COMFYUI_URL', getattr(settings, 'comfyui_url', None))\n"
            "  res['db_is_secret'] = isinstance(db_val, SecretStr)\n"
            "  if isinstance(db_val, SecretStr):\n"
            "    raw_secret = db_val.get_secret_value()\n"
            "    res['secret_masked'] = bool(raw_secret) and (raw_secret not in str(settings)) and (raw_secret not in repr(settings))\n"
            "  res['engine_is_path'] = isinstance(eng_val, Path)\n"
            "  res['comfy_is_str'] = isinstance(comfy_val, str) and bool(comfy_val)\n"
            "  fields = type(settings).model_fields\n"
            "  cf = fields.get('COMFYUI_URL') or fields.get('comfyui_url')\n"
            "  res['comfy_has_default'] = cf is not None and not cf.is_required()\n"
            "except Exception as e:\n"
            "  res['error'] = f'{type(e).__name__}: {e}'\n"
            "print(json.dumps(res))\n"
        )
        # Testa rodando de dentro de backend/app (pasta diferente da raiz!)
        sub_env = os.environ.copy()
        sub_env["PYTHONPATH"] = str(ROOT / "backend")
        proc = subprocess.run(
            [str(venv_py), "-c", probe_code],
            cwd=str(ROOT / "backend" / "app"),
            env=sub_env,
            capture_output=True,
            text=True,
            timeout=15,
        )
        import json as _json

        info: dict = {}
        if proc.returncode == 0 and proc.stdout.strip():
            try:
                info = _json.loads(proc.stdout.strip().splitlines()[-1])
            except Exception:
                info = {}

        checks.append(
            _print_result(
                bool(info.get("pydantic_settings")),
                "Pacote `pydantic-settings` instalado no backend/.venv",
                "Ative o venv em `backend/` e rode `pip install pydantic-settings`",
            )
        )
        checks.append(
            _print_result(
                bool(info.get("imported")),
                "`settings` importável de `app.core.config` mesmo rodando de outra pasta",
                f"Erro ao importar: {info.get('error') or 'confira RAIZ (.parent) e settings = Configuracao()'}",
            )
        )
        checks.append(
            _print_result(
                bool(info.get("is_base_settings")),
                "`settings` é uma instância de BaseSettings",
                "Crie `settings = Configuracao()` no fim do arquivo `config.py`",
            )
        )
        checks.append(
            _print_result(
                bool(info.get("db_is_secret")),
                "`DATABASE_URL` usa `SecretStr`",
                "Declare `DATABASE_URL: SecretStr` na classe",
            )
        )
        checks.append(
            _print_result(
                bool(info.get("secret_masked")),
                "Segredo `DATABASE_URL` fica mascarado em `print(settings)` / `repr(settings)`",
                "Use `SecretStr` para que a senha não apareça em texto puro",
            )
        )
        checks.append(
            _print_result(
                bool(info.get("engine_is_path")),
                "`STUDIO_ENGINE_DIR` é convertido para `Path`",
                "Declare `STUDIO_ENGINE_DIR: Path` na classe",
            )
        )
        checks.append(
            _print_result(
                bool(info.get("comfy_is_str")) and bool(info.get("comfy_has_default")),
                "`COMFYUI_URL` é `str` e possui valor padrão",
                "Declare `COMFYUI_URL: str = \"http://127.0.0.1:8188\"`",
            )
        )

    ok = all(checks)
    print("\n" + ("PARABÉNS! Step 4 aprovado — você já pode avançar para o Step 5!" if ok else "Quase lá! Corrija os itens [FAIL] acima e rode novamente."))
    return ok


def check_step_5() -> bool:
    print("\n=== w3Studio — Validando Step 5 (Primeiro teste com Pytest + TestClient) ===")
    checks: list[bool] = []

    venv_py = ROOT / "backend" / ".venv" / "Scripts" / "python.exe"
    test_file = ROOT / "backend" / "tests" / "test_health.py"

    checks.append(
        _print_result(
            test_file.is_file(),
            "Arquivo backend/tests/test_health.py existe",
            "Crie a pasta `backend/tests/` e o arquivo `backend/tests/test_health.py`",
        )
    )

    test_src = test_file.read_text(encoding="utf-8", errors="replace") if test_file.is_file() else ""
    checks.append(
        _print_result(
            "TestClient" in test_src and "/api/health" in test_src and "assert" in test_src,
            "`test_health.py` usa `TestClient`, chama `/api/health` e faz `assert`",
            "Escreva um teste chamando `client.get(\"/api/health\")` e validando `status_code` e `.json()` com `assert`",
        )
    )

    if venv_py.is_file():
        probe = subprocess.run(
            [
                str(venv_py),
                "-c",
                "import importlib.util, json; print(json.dumps({'pytest': importlib.util.find_spec('pytest') is not None, 'httpx': importlib.util.find_spec('httpx') is not None}))",
            ],
            capture_output=True,
            text=True,
            timeout=10,
        )
        import json as _json

        pkgs: dict = {}
        if probe.returncode == 0 and probe.stdout.strip():
            try:
                pkgs = _json.loads(probe.stdout.strip().splitlines()[-1])
            except Exception:
                pkgs = {}

        checks.append(
            _print_result(
                bool(pkgs.get("pytest")),
                "Pacote `pytest` instalado no backend/.venv",
                "Ative o venv em `backend/` e rode `pip install pytest httpx`",
            )
        )
        checks.append(
            _print_result(
                bool(pkgs.get("httpx")),
                "Pacote `httpx` instalado no backend/.venv (necessário para o TestClient)",
                "Ative o venv em `backend/` e rode `pip install pytest httpx`",
            )
        )

        pytest_ok = False
        if pkgs.get("pytest") and pkgs.get("httpx") and test_file.is_file():
            run_pt = subprocess.run(
                [str(venv_py), "-m", "pytest", "-q"],
                cwd=str(ROOT / "backend"),
                capture_output=True,
                text=True,
                timeout=30,
            )
            pytest_ok = run_pt.returncode == 0 and "passed" in run_pt.stdout
            if not pytest_ok:
                print(run_pt.stdout)
                if run_pt.stderr:
                    print(run_pt.stderr)

        checks.append(
            _print_result(
                pytest_ok,
                "`pytest -q` dentro de `backend/` passa 100% verde",
                "Rode `pytest -q` dentro de `backend/` e corrija os erros mostrados",
            )
        )

    ok = all(checks)
    print("\n" + ("PARABÉNS! Step 5 aprovado — Módulo 0 100% concluído!" if ok else "Quase lá! Corrija os itens [FAIL] acima e rode novamente."))
    return ok


VALIDATORS = {
    1: check_step_1,
    2: check_step_2,
    3: check_step_3,
    4: check_step_4,
    5: check_step_5,
}


def main(argv: list[str]) -> int:
    if len(argv) < 2 or not argv[1].isdigit():
        print("Uso: python scripts/check_step.py <numero_do_step>")
        print(f"Steps disponíveis neste validador: {sorted(VALIDATORS.keys())}")
        return 2
    step = int(argv[1])
    fn = VALIDATORS.get(step)
    if fn is None:
        print(f"Validador para Step {step} ainda não foi desbloqueado. Disponíveis: {sorted(VALIDATORS.keys())}")
        return 2
    return 0 if fn() else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
