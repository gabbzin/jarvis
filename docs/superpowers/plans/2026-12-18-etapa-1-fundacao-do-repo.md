# Etapa 1 — Fundação do repositório: plano de implementação

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Transformar o repo `gabbzin/jarvis` num monorepo TypeScript em que `docker compose up` sobe o núcleo NestJS + PostgreSQL com health check, com CI, ADRs e documentação desde o primeiro commit.

**Architecture:** Monorepo pnpm + Turborepo. `apps/core` (NestJS sobre `FastifyAdapter`) consome `packages/contracts` (schemas Zod). Os scripts atuais do setup dev são preservados em `tools/setup-dev/` (viram a semente da ferramenta "Controle do Desktop" na Fase 2). ADRs em `docs/adr`.

**Tech Stack:** Node 26 LTS, pnpm, Turborepo, TypeScript (strict), NestJS + `@nestjs/platform-fastify`, Zod 4, Vitest + SWC, `pg`, Docker Compose, PostgreSQL 17, GitHub Actions.

**Spec:** [Plano da Base — Fase 1 (Notion)](https://app.notion.com/p/43a49a0ebb06818283b8cade57acba15), seções 5 a 8, e [Decisões de Arquitetura (Notion)](https://app.notion.com/p/43a49a0ebb0681daad81daac9cec7277). Esta é a etapa 1 da seção 7.

## Global Constraints

- Framework do Core: NestJS com `@nestjs/platform-fastify` (recomendação, aguardando a escolha do Gabriel). Se ele escolher Fastify puro ou Hono, a Task 3 é reescrita antes da execução; as outras tasks não mudam.
- `apps/android` (Kotlin) não entra nesta etapa nem no workspace pnpm; só aparece no README como "etapas 5 e 6".

- Node `26` (LTS "Lithium"), declarado em `.nvmrc` e `engines`. Versões de libs: a estável mais recente no momento da implementação; antes de fixar a do TypeScript, confirmar que o NestJS/SWC suporta ela (TS 7 é o compilador nativo novo).
- TypeScript `strict: true` em todos os pacotes.
- Orçamento zero: nada que exija serviço pago.
- Tudo documentado: cada task que muda como rodar o projeto atualiza o README no mesmo commit.
- Comandos de shell na documentação precisam funcionar no **fish** (ex.: `set -x VAR valor`, nunca `export VAR=valor`).
- Nenhum segredo commitado: só `.env.example`; `.env` no `.gitignore`.
- O núcleo precisa rodar igual no notebook e numa VPS: toda configuração por variável de ambiente.

## Review Focus

- **Variável de ambiente faltando ou inválida** (ex.: `DATABASE_URL` ausente): o núcleo não sobe e o erro diz qual variável está errada. Teste na Task 3.
- **Postgres fora do ar:** o núcleo continua de pé e `GET /health` responde `503` com `db: "down"`, em vez de travar ou dar 500. Teste na Task 3.
- **Postgres demorando a subir no compose:** o `core` só inicia depois do healthcheck do Postgres. Verificação na Task 4.
- **README seguido no fish:** os comandos funcionam copiados direto no fish. Verificação na Task 6.
- **Scripts antigos continuam funcionando depois da mudança de pasta:** as instruções de symlink apontam pro novo caminho. Verificação na Task 1.

---

### Task 1: Preservar o setup dev atual em `tools/setup-dev/`

**Files:**
- Move: `bin/*` → `tools/setup-dev/bin/*` (com `git mv`, pra manter histórico)
- Move: `README.md` → `tools/setup-dev/README.md`
- Modify: `tools/setup-dev/README.md` (caminhos de instalação)

- [ ] **Step 1:** `git mv bin tools/setup-dev/bin && git mv README.md tools/setup-dev/README.md`
- [ ] **Step 2:** No `tools/setup-dev/README.md`, trocar `~/GitHub/jarvis/bin` por `~/GitHub/jarvis/tools/setup-dev/bin` nas duas opções de instalação, e trocar `export PATH=...` pela forma fish: `fish_add_path ~/GitHub/jarvis/tools/setup-dev/bin`. Adicionar no topo uma linha: "Ferramenta legada, anterior ao monorepo. Vai virar parte do Controle do Desktop na Fase 2."
- [ ] **Step 3: Verificar** `ls tools/setup-dev/bin` lista os 5 scripts e `git log --follow tools/setup-dev/bin/jarvis` mostra o commit `5e31dbb`.
- [ ] **Step 4: Commit** `git commit -m "chore: move setup dev scripts to tools/setup-dev"`

### Task 2: Raiz do monorepo e `packages/contracts`

**Files:**
- Create: `package.json`, `pnpm-workspace.yaml`, `turbo.json`, `tsconfig.base.json`, `.nvmrc`, `eslint.config.mjs`, `.prettierrc`, `.editorconfig`
- Modify: `.gitignore` (adicionar `node_modules/`, `dist/`, `.turbo/`, `.env`, `coverage/`)
- Create: `packages/contracts/package.json`, `packages/contracts/tsconfig.json`, `packages/contracts/src/index.ts`, `packages/contracts/src/health.ts`
- Test: `packages/contracts/src/health.test.ts`

**Interfaces:**
- Produces: `@jarvis/contracts` exporta `HealthResponseSchema` (Zod) e `type HealthResponse = z.infer<typeof HealthResponseSchema>`, com formato `{ status: 'ok' | 'degraded'; version: string; uptimeSeconds: number; db: 'up' | 'down' }`.
- Produces: scripts raiz `pnpm build`, `pnpm lint`, `pnpm typecheck`, `pnpm test`, todos via `turbo run <task>`.

Decisões fixas: `pnpm-workspace.yaml` com `apps/*` e `packages/*`; `turbo.json` com tasks `build` (dependsOn `^build`, outputs `dist/**`), `lint`, `typecheck` (dependsOn `^build`), `test` (dependsOn `^build`). `packages/contracts` compila com `tsc` pra `dist/` e é ESM.

- [ ] **Step 1: Teste que falha** em `health.test.ts`:
  - `aceita um health válido`: `HealthResponseSchema.parse({ status: 'ok', version: '0.1.0', uptimeSeconds: 3, db: 'up' })` não lança.
  - `rejeita db desconhecido`: `safeParse({ ...valido, db: 'maybe' }).success === false`.
  - `rejeita uptime negativo`: `safeParse({ ...valido, uptimeSeconds: -1 }).success === false`.
- [ ] **Step 2:** `pnpm --filter @jarvis/contracts test` → FAIL (módulo não existe).
- [ ] **Step 3:** Criar a raiz do monorepo e implementar `HealthResponseSchema` em `health.ts` (`uptimeSeconds` com `.nonnegative()`), reexportado por `index.ts`.
- [ ] **Step 4:** `pnpm install && pnpm test && pnpm lint && pnpm typecheck` → tudo verde.
- [ ] **Step 5: Commit** `git commit -m "chore: set up pnpm/turbo monorepo with contracts package"`

### Task 3: `apps/core` — NestJS com config validada e health check

**Files:**
- Create: `apps/core/package.json`, `apps/core/tsconfig.json`, `apps/core/vitest.config.ts`, `apps/core/.swcrc`
- Create: `apps/core/src/main.ts`, `apps/core/src/app.module.ts`
- Create: `apps/core/src/config/env.ts`
- Create: `apps/core/src/database/database.module.ts`
- Create: `apps/core/src/health/health.module.ts`, `health.controller.ts`, `health.service.ts`
- Test: `apps/core/src/config/env.test.ts`, `apps/core/src/health/health.service.test.ts`, `apps/core/test/health.e2e.test.ts`

**Interfaces:**
- Consumes: `HealthResponseSchema`, `HealthResponse` de `@jarvis/contracts`.
- Produces: `parseEnv(raw: Record<string, string | undefined>): Env`, com `Env = { NODE_ENV: 'development' | 'test' | 'production'; PORT: number; DATABASE_URL: string }`. `PORT` padrão `3000`; `NODE_ENV` padrão `development`. Em erro, lança `Error` cuja mensagem contém o nome de cada variável inválida.
- Produces: token de injeção `PG_POOL` (exportado de `database.module.ts`) com um `pg.Pool`. O ORM fica pra etapa 2; aqui é só o pool.
- Produces: `GET /health` → `200` com `HealthResponse` quando `db: 'up'`, `503` com `status: 'degraded'` e `db: 'down'` quando o `SELECT 1` falha ou passa de 1000 ms. `version` vem do `package.json` do core.

Decisão: Vitest + `unplugin-swc` no lugar do Jest padrão do Nest, pra ter o mesmo runner em todo o monorepo (decisão minha, registrar na ADR 0009). Health é a única rota sem auth; não devolve nada sensível.

- [ ] **Step 1: Testes que falham**
  - `env.test.ts`: `parseEnv({ DATABASE_URL: 'postgres://u:p@localhost:5432/jarvis' })` retorna `PORT === 3000`; `parseEnv({})` lança com mensagem contendo `DATABASE_URL`; `parseEnv({ DATABASE_URL: '...', PORT: 'abc' })` lança com mensagem contendo `PORT`.
  - `health.service.test.ts` (pool falso): quando `query` resolve, `check()` retorna `{ status: 'ok', db: 'up' }`; quando `query` rejeita, retorna `{ status: 'degraded', db: 'down' }`; quando `query` demora 2000 ms, retorna `db: 'down'` em até ~1100 ms (usar fake timers).
  - `health.e2e.test.ts` (sobe o app com `Test.createTestingModule` e `supertest`, usando `DATABASE_URL` do ambiente): `GET /health` → `200` e o corpo passa em `HealthResponseSchema.parse`. Pular com `describe.skipIf(!process.env.DATABASE_URL)`.
- [ ] **Step 2:** `pnpm --filter @jarvis/core test` → FAIL.
- [ ] **Step 3:** Implementar. `main.ts` cria o app com `NestFactory.create<NestFastifyApplication>(AppModule, new FastifyAdapter())` e escuta em `0.0.0.0`. Ele chama `parseEnv(process.env)` antes de criar o app, então variável errada derruba o processo com a mensagem clara. `HealthController` usa `@Res({ passthrough: true }) reply: FastifyReply` e `reply.status(503)`. No e2e, chamar `await app.getHttpAdapter().getInstance().ready()` antes do `supertest`. Fechar o pool em `onModuleDestroy`.
- [ ] **Step 4:** Subir um Postgres temporário e rodar tudo:
  `docker run -d --rm --name jarvis-pg-test -e POSTGRES_PASSWORD=jarvis -p 5432:5432 postgres:17` e depois, no fish, `set -x DATABASE_URL postgres://postgres:jarvis@localhost:5432/postgres; pnpm --filter @jarvis/core test` → PASS (e2e incluído). Parar o container no fim.
- [ ] **Step 5: Commit** `git commit -m "feat(core): bootstrap NestJS core with env validation and health check"`

### Task 4: Docker Compose

**Files:**
- Create: `apps/core/Dockerfile`, `.dockerignore`, `docker-compose.yml`, `.env.example`

Decisões fixas: Dockerfile multi-stage (`node:26-slim`), com `corepack enable`, build via `pnpm --filter @jarvis/core... build` e `pnpm deploy --filter @jarvis/core --prod` pro estágio final; roda como usuário `node`. Compose com dois serviços:
- `db`: `postgres:17`, volume nomeado `jarvis-pgdata`, `healthcheck` com `pg_isready`, **sem** publicar a porta 5432 pro host.
- `core`: build de `apps/core/Dockerfile`, `env_file: .env`, `depends_on: db: condition: service_healthy`, porta `127.0.0.1:${PORT:-3000}:3000` (só localhost; acesso externo é via túnel, conforme o spec), `restart: unless-stopped`.

`.env.example` tem `POSTGRES_PASSWORD`, `DATABASE_URL=postgres://postgres:${POSTGRES_PASSWORD}@db:5432/jarvis`, `PORT=3000`, `NODE_ENV=production`.

- [ ] **Step 1:** Escrever os arquivos.
- [ ] **Step 2: Verificar** `cp .env.example .env` (trocar a senha), `docker compose up -d --build`, e `curl -s localhost:3000/health` → JSON com `"status":"ok"` e `"db":"up"`.
- [ ] **Step 3: Verificar o caso degradado** `docker compose stop db`, `curl -s -o /dev/null -w '%{http_code}' localhost:3000/health` → `503`. `docker compose start db` e o health volta pra `200` sem reiniciar o core.
- [ ] **Step 4: Commit** `git commit -m "chore: add docker compose for core and postgres"`

### Task 5: CI no GitHub Actions

**Files:**
- Create: `.github/workflows/ci.yml`

Decisões fixas: roda em `push` pra `main` e em `pull_request`. Job `check` em `ubuntu-latest`: `pnpm/action-setup`, `actions/setup-node` com `node-version-file: .nvmrc` e cache pnpm, `pnpm install --frozen-lockfile`, `pnpm lint`, `pnpm typecheck`, `pnpm test` com um service container `postgres:17` e `DATABASE_URL` apontando pra ele (assim o e2e roda no CI). Job `docker`: `docker build -f apps/core/Dockerfile .` sem push.

- [ ] **Step 1:** Escrever o workflow.
- [ ] **Step 2: Verificar** abrir o PR desta etapa e confirmar os dois jobs verdes no GitHub.
- [ ] **Step 3: Commit** `git commit -m "ci: add lint, typecheck, test and docker build workflow"`

### Task 6: ADRs e documentação

**Files:**
- Create: `docs/adr/README.md` (índice + template), `docs/adr/0001-construir-do-zero.md` até `docs/adr/0010-redis-adiado.md`
- Create: `docs/architecture.md`
- Create: `README.md` (raiz)
- Create: `CLAUDE.md`

Conteúdo fixo:
- ADRs no formato do Notion (Status, Contexto, Decisão, Consequências), uma por arquivo, em português, data 2026-12-18, com a numeração final da página de ADRs do Notion:
  0001 construir do zero; 0002 Core em TypeScript + Vercel AI SDK + multi-modelo (Gemini, Claude, Ollama), com o framework escolhido; 0003 rede e acesso (login por dispositivo obrigatório, Tailscale como caminho de acesso no notebook e opcional na VPS, daemon local via systemd); 0004 contratos de borda em Zod e respostas adaptadas por dispositivo; 0005 Mobilidade DF com Routes API e fallback GTFS (`Status: Proposta`); 0006 Core em Docker no notebook, portável pra VPS; 0007 apertar pra falar, wake word só no notebook depois; 0008 voz em pipeline STT → LLM → TTS com ports & adapters, Gemini Live como evolução; 0009 monorepo e clientes (CLI, Tauri + React no desktop, Kotlin nativo no Android e Wear OS num projeto Gradle com `phone`, `wear` e `shared`; Vitest + SWC como runner TS); 0010 Redis adiado pra Fase 2. Todas `Status: Aceita`, exceto 0005. Contexto e consequências vêm da página de ADRs e do Plano da Base no Notion.
- `docs/architecture.md`: diagrama e módulos da seção 6 do spec, marcando o que já existe (core + health) e o que é etapa futura.
- `README.md` raiz: o que é o Jarvis em 3 linhas, estrutura de pastas, pré-requisitos (Node 26, pnpm via corepack, Docker), como rodar com comandos em fish, como rodar testes, link pras ADRs, pro `tools/setup-dev` e pro Notion.
- `CLAUDE.md`: regras do projeto pra agentes: toda decisão nova vira ADR em `docs/adr` no mesmo PR; README atualizado quando mudar como roda; comandos de doc em fish; Notion é doc escrita e não espelha ADR.

- [ ] **Step 1:** Escrever os arquivos.
- [ ] **Step 2: Verificar** num shell fish limpo, seguir o README do zero (`git clone`, `corepack enable`, `pnpm install`, `cp .env.example .env`, `docker compose up -d --build`, `curl localhost:3000/health`) e confirmar `"status":"ok"`. Todo comando copiado roda sem ajuste.
- [ ] **Step 3: Commit** `git commit -m "docs: add ADRs 0001-0010, architecture and README"`
