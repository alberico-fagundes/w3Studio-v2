# w3Studio — Currículo Vivo (Estilo freeCodeCamp)

**Pasta do projeto:** `C:\Users\alber\Projects\w3Studio`
**Stack:** React 18 + TypeScript (Vite + Tailwind + TanStack Query) • FastAPI (Python 3.12 + Pydantic v2 + WebSockets) • PostgreSQL 16 (SQLAlchemy 2.0 + Alembic) • Adaptador `animacao-studio`

> **Como funciona cada Step:**
> 1. Leia o **Card do Step** (Conceito + Exemplo curto + Sua Tarefa).
> 2. Escreva o código / crie os arquivos você mesmo.
> 3. Valide rodando `python scripts/check_step.py <numero>` (ou me chame aqui no chat para validar e destravar o próximo Step!).

---

## Módulo 0 — Ambiente, Postgres & Primeiro Endpoint (Steps 1–5)
- [x] **Step 1:** Inicializar pasta `w3Studio`, Git (`git init`), `.gitignore`, `README.md` e pastas `backend/` + `frontend/`.
- [x] **Step 2:** Instalar/subir **PostgreSQL 16** (nativo no Windows — ~40 MB RAM, ideal para sua máquina de 16 GB + RTX 3060!) e configurar `.env` + `.env.example`.
- [x] **Step 3:** Criar ambiente virtual Python em `backend/.venv`, instalar FastAPI + Uvicorn e criar `GET /api/health` + explorar `/docs`.
- [x] **Step 4:** Configurar **Pydantic Settings** (`backend/app/core/config.py`) lendo `DATABASE_URL` e `STUDIO_ENGINE_DIR` do `.env` sem expor segredos.
- [x] **Step 5:** Escrever e rodar o primeiro teste automatizado com **Pytest + TestClient**.

## Módulo 1 — PostgreSQL Real, SQLAlchemy 2.0 & Alembic (Steps 6–12)
- [ ] **Step 6:** Configurar conexão SQLAlchemy 2.0 + `SessionLocal` + dependency `get_db()`.
- [ ] **Step 7:** Configurar **Alembic** e gerar a migration inicial.
- [ ] **Step 8:** Criar models `Tenant` (organização; no modo local existe 1 tenant padrão) e `Project` (com `tenant_id` FK) + migration.
- [ ] **Step 9:** Criar model `Asset` (`category`, `sheet_layout`, `group_members`).
- [ ] **Step 10:** Criar models `Episode`, `Scene` e `SceneAsset` (1:N e N:N).
- [ ] **Step 11:** Criar models `SceneVersion` (histórico A/B) e `GpuJob` (fila persistente).
- [ ] **Step 12:** Criar testes de integração gravando e consultando dados reais no PostgreSQL.

## Módulo 2 — API REST Profissional & Cofre de Ativos (Steps 13–19)
- [ ] **Step 13:** Schemas Pydantic v2 (`ProjectCreate`, `ProjectRead`) e CRUD `/api/projects`.
- [ ] **Step 14:** Storage seguro (`atomic_write_bytes` + anti path-traversal + backups).
- [ ] **Step 15:** CRUD `/api/projects/{id}/assets` + validação de `sheet_layout`.
- [ ] **Step 16:** Upload de imagens PNG/JPG/WebP com validação de magic bytes (`POST /api/assets/{id}/reference`).
- [ ] **Step 17:** Endpoint `POST /api/assets/{id}/compose-group-sheet`.
- [ ] **Step 18:** Importador de projetos existentes do `animacao-studio` para o PostgreSQL.
- [ ] **Step 19:** CRUD de Episódios + Roteiros Markdown + Upload de Áudio externo.

## Módulo 3 — Motor de IA, Orçamento 5-Slots & WebSockets GPU (Steps 20–26)
- [ ] **Step 20:** Serviço de Orçamento Multimodal (5 slots + `prefer_clean_environment` + `Figure N`).
- [ ] **Step 21:** Engine Adapter conectando FastAPI ao `animacao-studio` (`FLUX.2 Klein 9B KV`, `Flux Kontext`, `SDXL+IPA`).
- [ ] **Step 22:** Upload inline de imagem por cena (`POST /api/scenes/{id}/upload-image` + `SceneVersion` + invalidação SHA-256).
- [ ] **Step 23:** Histórico A/B + Restore (`GET /api/scenes/{id}/versions`, `POST /api/scenes/{id}/restore/{version_id}`).
- [ ] **Step 24:** Worker GPU com `.gpu.lock`, avanço de seed (`regen_count`) e atualização no Postgres.
- [ ] **Step 25:** WebSocket `/ws/jobs/{id}` + bridge de progresso real do ComfyUI (step-a-step + ETA).
- [ ] **Step 26:** Endpoints de Produção (Passo 1, Hero Veo/Whisk, Render Final com QA Gate 409) + `GET /api/outputs` com HTTP Range 206.

## Módulo 4 — React + TypeScript + Tailwind (Steps 27–32)
- [ ] **Step 27:** Criar app Vite + React 18 + TypeScript + Tailwind CSS.
- [ ] **Step 28:** Cliente HTTP tipado (`src/api/client.ts`) + TanStack Query.
- [ ] **Step 29:** Tipos TypeScript espelhando Pydantic.
- [ ] **Step 30:** Layout Cinema (Sidebar, seletor Projeto/Episódio, badge GPU/ComfyUI ao vivo).
- [ ] **Step 31:** Biblioteca de componentes (`Modal`, `ImageLightbox`, `VideoModal`, `Toast`, `UploadDropzone`).
- [ ] **Step 32:** Configurar Vitest + React Testing Library e testar primeiros componentes.

## Módulo 5 — Tela Cofre de Ativos Pro (Steps 33–37)
- [ ] **Step 33:** Listagem por abas (`Personagens`, `Animais`, `Ambientes`, `Objetos`) + busca.
- [ ] **Step 34:** Formulário de Ativo com seletor explícito de `sheet_layout`.
- [ ] **Step 35:** Drag-and-drop de upload de imagem + lightbox em tela cheia.
- [ ] **Step 36:** Geração de Model Sheet local (`FLUX.2 Klein` / `Flux Kontext`) + fila ao vivo.
- [ ] **Step 37:** Compositor visual de Folha de Grupo em 1 clique.

## Módulo 6 — Storyboard & Diretor Pro (Steps 38–42)
- [ ] **Step 38:** Filmstrip das cenas + Player de Áudio Mestre sincronizado.
- [ ] **Step 39:** Medidor em tempo real dos 5 Slots Multimodais com miniaturas clicáveis (Lightbox).
- [ ] **Step 40:** Inspetor do Diretor (prompt, `motion_prompt`, `seed_override`, `continuity_anchor`).
- [ ] **Step 41:** Modal de Dry-Run com chips clicáveis (pop-up) + prévia da próxima seed.
- [ ] **Step 42:** Regenerar 1 cena direto do inspetor sem F5.

## Módulo 7 — Revisão QA Pro, Comparador A/B, Vídeos & Release (Steps 43–48)
- [ ] **Step 43:** Grade de Revisão QA com atalhos de teclado (`A`, `R`, setas) + filtros.
- [ ] **Step 44:** Botão `⬆ Upload Imagem` inline em cada cena.
- [ ] **Step 45:** Comparador A/B (slider antes/depois + histórico de versões + Restore em 1 clique).
- [ ] **Step 46:** Barra flutuante de Fila GPU em Tempo Real via WebSocket (progresso real + ETA + Cancelar).
- [ ] **Step 47:** Tela de Produção Final + Central de Mídia (`/videos` — **Vídeos & Áudios**) com player cinema (9:16 e 16:9), player de áudios/vozes, download e folha de contatos + suporte ao **Modo Documentário Cinematográfico** (`cinema_historico`, `beat_sec: 8.5s`, mixagem de SFX nativo do Veo 3 em `-22 dB` e flag `subtitles: false`).
- [ ] **Step 48:** Script 1-clique `iniciar_w3studio.bat` + revisão final + push no GitHub.

## Módulo 8 — SaaS-ready (rascunho, Steps 49–56)
- [ ] **Step 49:** Autenticação (cadastro/login, hash de senha, JWT access + refresh) e model `User` com papéis (`owner`, `editor`, `viewer`) por tenant.
- [ ] **Step 50:** Dependency `get_current_tenant` e filtro obrigatório por `tenant_id` em todos os routers existentes.
- [ ] **Step 51:** Row-Level Security no PostgreSQL como segunda barreira de isolamento + testes provando que tenant A nunca lê dados do tenant B.
- [ ] **Step 52:** Storage isolado por tenant (`storage/<tenant_id>/...`) reforçando o anti path-traversal do Step 14.
- [ ] **Step 53:** Planos e cotas (`Plan`, `Usage`): limites de projetos, armazenamento e minutos de GPU por tenant.
- [ ] **Step 54:** Fila de GPU multi-tenant: justiça entre tenants, prioridade por plano, cancelamento e medição de uso por `GpuJob`.
- [ ] **Step 55:** Workers de GPU desacoplados do app (processo separado / nuvem) falando com a fila persistente no Postgres.
- [ ] **Step 56:** Billing (provedor de pagamento + webhooks), auditoria (`AuditLog`), observabilidade e checklist de deploy.
