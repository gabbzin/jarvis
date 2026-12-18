# Arquitetura do Jarvis

Visão técnica do sistema. As decisões e os porquês estão em [`docs/adr`](adr/README.md); a visão de produto, o roadmap e as ideias ficam no Notion.

Legenda: ✅ existe no repo · 🔜 etapa futura da Fase 1 · 🗓️ Fase 2 ou depois.

## Visão geral

```
  ThinkPad (Tauri)   Galaxy S24 (Kotlin)   Watch 7 (Kotlin)   CLI de teste
         \                  |                    |               /
          \_________________|____________________|______________/
                    WebSocket + HTTPS (autenticado, via Tailscale)
                                      |
                   ┌──────────────────▼──────────────────┐
                   │          Jarvis Core (NestJS)       │
                   │  Auth · Devices · Conversation      │
                   │  Voice (STT/TTS) · LLM · Tools(MCP) │
                   └──────┬───────────┬──────────┬───────┘
                          │           │          │
                    PostgreSQL    Providers   Servidores MCP
                                  (Groq,        (Fase 2)
                                   Gemini,
                                   Piper...)
```

## Núcleo (`apps/core`)

NestJS sobre Fastify (ADR 0002).

| Módulo               | Responsabilidade                                                                            | Estado          |
| -------------------- | ------------------------------------------------------------------------------------------- | --------------- |
| `config`             | Valida as variáveis de ambiente com Zod e falha cedo com o nome da variável errada          | ✅              |
| `DatabaseModule`     | Pool do PostgreSQL (`PG_POOL`). O ORM entra na etapa 2                                      | ✅              |
| `HealthModule`       | `GET /health`: `200` com `db: "up"`, `503` com `db: "down"` se o banco não responder em 1 s | ✅              |
| `AuthModule`         | Conta única do dono, JWT curto e refresh token por dispositivo                              | 🔜 etapa 2      |
| `DevicesModule`      | Cadastro, pareamento por código/QR e revogação de dispositivos                              | 🔜 etapa 2      |
| `ConversationModule` | Orquestra fala → STT → LLM → TTS e guarda o histórico                                       | 🔜 etapas 2 e 3 |
| `LlmModule`          | Porta `LlmProvider`, implementada com o Vercel AI SDK, e roteador de modelos                | 🔜 etapa 2      |
| `VoiceModule`        | Portas `SttProvider` e `TtsProvider` com adapters                                           | 🔜 etapa 3      |
| `ToolsModule`        | Host MCP; na Fase 1, só uma tool de exemplo                                                 | 🔜              |
| Gateway WebSocket    | Sessão de voz em tempo real                                                                 | 🔜 etapa 2      |

## Contratos (`packages/contracts`)

Schemas Zod compartilhados (ADR 0004). Hoje: `HealthResponseSchema`.

Protocolo de voz planejado (etapa 2):

- Cliente → núcleo: `session.start`, `audio.chunk`, `audio.end`, `text.input`, `session.cancel`
- Núcleo → cliente: `transcript.final`, `reply.text.delta`, `reply.audio.chunk`, `reply.done`, `error`

## Infra

- `docker-compose.yml`: `db` (PostgreSQL 17, sem porta publicada) e `core` (porta só em `127.0.0.1`), com healthcheck nos dois (ADR 0006).
- CI no GitHub Actions: format, lint, typecheck, testes com Postgres de verdade e build da imagem, agregados no check `CI`. Fluxo `developer` → `main` com promoção e release automáticos ([fluxo Git](fluxo-git-e-releases.md)).

## Clientes

| Cliente   | Stack                                   | Estado     |
| --------- | --------------------------------------- | ---------- |
| CLI       | TypeScript                              | 🔜 etapa 2 |
| Desktop   | Tauri 2 + React, atalho no Hyprland     | 🔜 etapa 4 |
| Android   | Kotlin + Compose (`apps/android/phone`) | 🔜 etapa 5 |
| Wear OS   | Kotlin + Compose (`apps/android/wear`)  | 🔜 etapa 6 |
| Wake word | Offline, só no notebook                 | 🔜 etapa 7 |

## Ferramentas legadas

`tools/setup-dev`: scripts que abrem o ambiente de desenvolvimento no Hyprland com trilha e voz. Vão virar parte do Controle do Desktop na Fase 2. 🗓️
