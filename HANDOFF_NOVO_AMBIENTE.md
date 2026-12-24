# Handoff — Como Continuar o Projeto **w3Studio (v2)** em Outro Ambiente / Nova Conversa

Este arquivo existe para **dividir perfeitamente as atividades**:
- **Ambiente A (Produção de Vídeos):** pasta `C:\Users\alber\animacao-studio` + `C:\Users\alber\Projects\cinema-studio-app` → criação de episódios, roteiros, revisão visual, renders e publicação.
- **Ambiente B (Desenvolvimento & Aprendizado do w3Studio v2):** pasta `C:\Users\alber\Projects\w3Studio` *(ou `D:\PROJETOS\w3Studio`, se copiar esta pasta inteira para lá!)* → construção guiada do app v2 passo a passo estilo freeCodeCamp.

---

## 1. Como abrir o novo ambiente (passo a passo rápido)

1. *(Opcional, se quiser trabalhar no drive `D:`)* Copie a pasta inteira `C:\Users\alber\Projects\w3Studio` para `D:\PROJETOS\w3Studio`.
2. Abra uma **nova conversa / janela do Antigravity** apontando o workspace diretamente para a pasta `w3Studio` (`C:\Users\alber\Projects\w3Studio` ou `D:\PROJETOS\w3Studio`).
3. Cole o **Prompt Inicial** abaixo na primeira mensagem da nova conversa.

> **Importante:** Você NÃO perde nada ao abrir outra conversa — toda a arquitetura, decisões técnicas, lições da v1, checklist dos 48 Steps e validador automático já estão salvos aqui dentro:
> - `ARQUITETURA_W3STUDIO.md`
> - `CURRICULO_W3STUDIO.md`
> - `scripts/check_step.py`

---

## 2. Prompt Inicial (copie e cole na nova conversa do w3Studio)

```text
Olá! Estamos iniciando um ambiente dedicado exclusivamente ao desenvolvimento do **w3Studio (Cinema Studio v2)** no formato didático estilo **freeCodeCamp** (eu escrevo o código passo a passo enquanto aprendo, e você atua como mentor + validador automático).

Por favor, leia primeiro os arquivos deste workspace:
1. `ARQUITETURA_W3STUDIO.md`
2. `CURRICULO_W3STUDIO.md`
3. `scripts/check_step.py`

Regras obrigatórias desta sessão:
- **Modo Ensino (estilo freeCodeCamp):** NÃO programe o app inteiro por mim. A cada Step, apresente um **Card Didático** curto contendo:
  1. **Conceito** (direto ao ponto)
  2. **Exemplo curto de código**
  3. **Sua Tarefa neste Step** (exatamente o que devo criar/editar)
  4. **Check your code** (validação automática via `scripts/check_step.py` / `pytest` / `vitest`)
- Só avance para o próximo Step depois que eu executar e a validação ficar 100% verde (`[PASS]`), atualizando `[x]` no `CURRICULO_W3STUDIO.md`.
- **Arquitetura fechada:** React 18 + TypeScript (Vite + Tailwind + TanStack Query) + FastAPI (Python + Pydantic v2 + WebSockets) + PostgreSQL 16 nativo (SQLAlchemy 2.0 + Alembic) + Adaptador para o motor já existente em `C:\Users\alber\animacao-studio` (NÃO reescrever o motor de IA/áudio/vídeo).
- **Hardware do meu PC:** Windows + RTX 3060 12GB + 16GB RAM (por isso preferimos PostgreSQL 16 nativo ~40 MB RAM no lugar de Docker Desktop).
- **Regra universal de engenharia:** nenhuma gambiarra específica de uma história; tudo genérico para qualquer estilo/formato de animação.

Confira em que Step estamos no `CURRICULO_W3STUDIO.md` (começando pelo Módulo 0 — Step 1) e já me apresente o Card do próximo Step pendente (ou valide o Step 1 se eu já tiver feito)!
```

---

## 3. Referência Rápida dos Repositórios do Ecossistema (Somente Leitura para o w3Studio)

- **Motor de IA / Áudio / Vídeo (Engine):** `C:\Users\alber\animacao-studio`
- **App v1 (Referência funcional):** `C:\Users\alber\Projects\cinema-studio-app`
- **App v2 (Este projeto):** `C:\Users\alber\Projects\w3Studio` (ou `D:\PROJETOS\w3Studio`)
