"""Validador automático estilo freeCodeCamp ('Check your code') para o currículo w3Studio."""

from __future__ import annotations

import sys
from pathlib import Path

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


VALIDATORS = {
    1: check_step_1,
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
