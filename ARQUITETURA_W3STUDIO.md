# w3Studio — Arquitetura Completa (Cinema Studio v2)

> **Princípio Central:** O **`animacao-studio`** (`C:\Users\alber\animacao-studio`) continua sendo o **motor de execução** (Áudio-First, Whisper, Diretor, `FLUX.2 [klein] 9B KV`, `Flux Kontext`, `SDXL+IP-Adapter`, `Wan 2.2`, FFmpeg e `.gpu.lock`). O **`w3Studio`** é a plataforma full-stack v2 construída passo a passo de forma didática (estilo freeCodeCamp) para controle total de múltiplos projetos/estilos de animação, Cofre de Ativos, Storyboard, Revisão QA com upload inline e comparador A/B, Sala de Exibição (`/videos`), banco PostgreSQL 16 e progresso GPU em tempo real via WebSocket.

---

## 1. Stack Tecnológica Definida

| Camada | Tecnologia | Motivo |
|---|---|---|
| **Frontend** | **React 18 + TypeScript + Vite + Tailwind CSS + TanStack Query** | Componentes tipados, cache de API limpo, editor visual rico (timeline, comparador A/B, drag-and-drop, lightbox, player cinema). |
| **Backend API** | **FastAPI (Python 3.12+) + Pydantic v2 + Uvicorn** | Integração nativa com o motor Python `animacao-studio`, Swagger `/docs` automático e **WebSockets nativos**. |
| **Banco de Dados** | **PostgreSQL 16 (nativo no Windows) + SQLAlchemy 2.0 + Alembic** | Banco relacional de produção desde o início; nativo consome ~40 MB RAM (vs 2–4 GB do Docker Desktop), preservando os 16 GB de RAM para ComfyUI + RTX 3060 12GB. |
| **Tempo Real (GPU)** | **WebSockets (`/ws/jobs`) + ComfyUI WS Bridge** | Barra de progresso real clipe-a-clipe e step-a-step com ETA, sem travar nem precisar de F5. |
| **Testes / Validador** | **Pytest (backend) + Vitest (frontend) + `scripts/check_step.py`** | Validação automática estilo freeCodeCamp ("Check your code") em cada Step. |

---

## 2. Estrutura de Pastas Alvo (`w3Studio/`)

```text
w3Studio/
├── ARQUITETURA_W3STUDIO.md        # Este documento de arquitetura
├── CURRICULO_W3STUDIO.md          # Checklist vivo dos 48 Steps (Módulos 0..7)
├── HANDOFF_NOVO_AMBIENTE.md       # Guia + prompt pronto para iniciar em outro ambiente
├── scripts/
│   └── check_step.py              # Validador automático por Step
├── .gitignore                     # Criado pelo usuário no Step 1
├── README.md                      # Criado pelo usuário no Step 1
├── .env.example / .env            # DATABASE_URL, STUDIO_ENGINE_DIR, COMFYUI_URL
├── backend/
│   ├── pyproject.toml
│   ├── alembic.ini
│   ├── alembic/versions/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/                  # config.py, database.py, storage.py
│   │   ├── models/                # Project, Asset, Episode, Scene, SceneAsset, SceneVersion, GpuJob
│   │   ├── schemas/               # Pydantic v2 Request/Response
│   │   ├── routers/               # /projects, /assets, /episodes, /scenes, /outputs, /jobs, /ws
│   │   ├── services/              # Orçamento 5-Slots, QA Gate, SHA-256 sync
│   │   └── engine_adapter/        # Ponte limpa para C:\Users\alber\animacao-studio
│   └── tests/
└── frontend/
    ├── package.json
    ├── vite.config.ts
    └── src/
        ├── api/                   # Cliente HTTP tipado + hook WebSocket
        ├── components/            # Modal, ImageLightbox, VideoModal, SlotMeter, CompareAB, UploadDropzone, GpuQueueBar
        ├── pages/                 # ProjectsPage, VaultPage, StoryboardPage, ReviewPage, ProductionPage, VideosPage
        └── tests/
```

---

## 3. Modelagem do Banco de Dados (PostgreSQL 16)

```mermaid
erDiagram
    TENANTS ||--o{ PROJECTS : owns
    PROJECTS ||--o{ ASSETS : owns
    PROJECTS ||--o{ EPISODES : contains
    EPISODES ||--o{ SCENES : has
    SCENES ||--o{ SCENE_ASSETS : uses
    ASSETS ||--o{ SCENE_ASSETS : referenced_by
    SCENES ||--o{ SCENE_VERSIONS : tracks_history
    EPISODES ||--o{ GPU_JOBS : runs

    TENANTS {
        uuid id PK
        string slug UK
        string name
        string plan
        timestamp created_at
    }
    PROJECTS {
        uuid id PK
        uuid tenant_id FK
        string slug UK
        string name
        string default_style
        string default_format
        int base_seed
        timestamp created_at
    }
    ASSETS {
        uuid id PK
        uuid project_id FK
        string slug
        string category
        string display_name
        string sheet_layout
        text canonical_description_en
        jsonb group_members
        string ref_path
    }
    EPISODES {
        uuid id PK
        uuid project_id FK
        string slug
        string title
        text script_markdown
        string audio_path
        string active_engine
        string motion_mode
        string output_mp4_path
        string status
    }
    SCENES {
        uuid id PK
        uuid episode_id FK
        int scene_index
        int start_ms
        int end_ms
        text narration
        text image_prompt
        text motion_prompt
        string qa_status
        text qa_notes
        int seed_used
        int regen_count
        int continuity_anchor_index
        string image_path
        string animation_path
        string animated_source_sha256
        string veo_override_path
    }
    SCENE_ASSETS {
        uuid id PK
        uuid scene_id FK
        uuid asset_id FK
        string role
        int slot_order
    }
    SCENE_VERSIONS {
        uuid id PK
        uuid scene_id FK
        int version_number
        string source
        int seed_used
        string image_path
        timestamp created_at
    }
    GPU_JOBS {
        uuid id PK
        uuid episode_id FK
        string job_type
        string status
        float progress_pct
        string current_stage
        int current_scene_index
        int eta_seconds
        jsonb logs_json
    }
```

---

## 4. Fluxo em Tempo Real (WebSocket + GPU Lock)

```mermaid
sequenceDiagram
    participant UI as React (w3Studio)
    participant API as FastAPI + WebSocket
    participant DB as PostgreSQL 16
    participant ENG as animacao-studio / ComfyUI (RTX 3060)

    UI->>API: POST /api/episodes/{id}/regenerate (scenes, engine=flux2_klein)
    API->>DB: INSERT gpu_jobs (status='queued')
    API-->>UI: 202 Accepted (job_id)
    UI->>API: WS /ws/jobs/{job_id}
    API->>ENG: Adquire .gpu.lock + envia workflow FLUX.2 Klein 9B KV
    loop Step-a-step do ComfyUI
        ENG-->>API: Evento de progresso (step 2/4, cena #15)
        API->>DB: UPDATE gpu_jobs (progress_pct, eta_seconds)
        API-->>UI: WS push JSON (barra ao vivo sem F5)
    end
    ENG-->>API: PNG final salvo com escrita atômica
    API->>DB: INSERT scene_versions + UPDATE scenes (seed_used, regen_count+1)
    API-->>UI: WS event completed → UI atualiza thumbnail na hora
```

---

## 4.1 Evolução SaaS Multi-tenant (Módulo 8)

**Decisão:** manter monorepo (`backend/` + `frontend/`). A prontidão SaaS vem do design, não da divisão de repositórios.

- **Tenant desde o Step 8:** `Tenant → Project → Asset/Episode/Scene`. No modo local existe 1 tenant padrão, então o app funciona igual hoje.
- **Isolamento em 2 camadas:** filtro por `tenant_id` na aplicação + Row-Level Security no PostgreSQL.
- **Auth:** `User` com papéis (`owner`, `editor`, `viewer`) e JWT.
- **Storage:** `storage/<tenant_id>/...` com anti path-traversal.
- **GPU:** fila persistente (`gpu_jobs`) com justiça entre tenants, cotas por plano e medição de uso. Workers de GPU rodam desacoplados do app, localmente ou em nuvem.
- **Billing e auditoria:** `Plan`, `Usage`, `AuditLog` e webhooks de pagamento.

---

## 5. Lições Universais da v1 que o w3Studio Deve Herdar Nativamente

1. **Zero gambiarras específicas de história:** toda regra deve funcionar para qualquer estilo (aquarela, ghibli, 2D, 3D, quadrinhos, cinema) e formato (9:16 ou 16:9).
2. **Motor local calibrado (RTX 3060 12GB + 16GB RAM):** `FLUX.2 [klein] 9B KV (Q6_K)` com `prefer_clean_environment=true` e `sheet_layout` explícito (`single`, `turnaround_2view`, `turnaround_2view_vertical`).
3. **Avanço determinístico de seed:** incrementar `regen_count` e persistir `seed_used` a cada tentativa para nunca gerar imagens idênticas em cache.
4. **Integridade SHA-256 keyframe ↔ animação:** armazenar `animated_source_sha256` e invalidar animações cacheadas se os pixels do keyframe mudarem (mesmo com mtime preservado).
5. **Estabilidade Wan 2.2 multi-personagem:** sanitizar `motion_prompt` em cenas com 2+ personagens (evitar coreografia fina de dedos/mãos) e respeitar troca para `animate_priority='camera'`.
6. **UX Essencial:** Lightbox clicável em todos os templates/chips, botão `⬆ Upload Imagem` inline por cena, Comparador A/B de versões, Sala de Exibição (`/videos` unificada **Vídeos & Áudios**) com HTTP Range 206 e CTA imediato "▶ Assistir Vídeo" ao terminar render.
7. **Modo Documentário Cinematográfico Fotorrealista (Upgrade pós-áudio — engenharia reversa Reel histórico 35mm):**
   - Novo estilo **`cinema_historico`** (fotorrealismo 35mm, luz difusa natural, paleta dessaturada) em `config/styles.json` gerando keyframes 100% locais via `FLUX.2 [klein]` + Cofre de Ativos (objeto-âncora fixo atravessando múltiplos cenários).
   - Modo de ritmo **`documentario`** (`beat_sec: 8.5s` → apenas ~10–12 clipes longos para 2 min, maximizando eficiência com **Google Flow / Veo 3** ou **Kling**).
   - **Preservação e mixagem do SFX nativo dos clipes Veo 3** (`-22 dB` por baixo da narração + trilha, em vez de descartar com `-an` no `composer.py`).
   - Flag opcional **`subtitles: false`** por história/episódio para vídeos documentais 100% limpos (mantendo apenas a assinatura `@mondolab.tv`).
8. **Exportador Multi-Plataforma Universal (1 episódio → todas as redes):**
   - A partir de 1 único render pronto, gera automaticamente em `output/pacotes/<slug>/`: **`_reels_shorts_9x16.mp4`** (Instagram Reels / TikTok / YouTube Shorts / Facebook Reels), **`_youtube_16x9.mp4`** (widescreen cinematográfico sem tarjas pretas), **`_facebook_feed_4x5.mp4`** (vertical largo sem cortar legendas/MathBadges), **`thumbnail_youtube_16x9.jpg`** (`1280×720`) e **`POST_KIT.md`** (títulos, descrições, CTAs e hashtags prontos).
   - Suporta também **produção nativa 16:9** para vídeos longos YouTube/Facebook (6–10 min em `pacing: documentario` + Gemini TTS blindado em atos).
