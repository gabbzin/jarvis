# Jarvis

Assistente pessoal de IA por voz, construído do zero. Você aperta um botão no notebook, no celular ou no relógio, fala, e ouve a resposta. A base é feita pra receber ferramentas (MCP) depois.

> Status: **Fase 1, etapa 1** (fundação do repo). O núcleo sobe com health check; voz, apps e ferramentas vêm nas próximas etapas.

## Estrutura

```
apps/
  core/            núcleo NestJS (cérebro do Jarvis)
packages/
  contracts/       schemas Zod compartilhados entre núcleo e clientes
tools/
  setup-dev/       scripts legados do setup dev no Hyprland
docs/
  adr/             decisões de arquitetura
  architecture.md  visão técnica
docker-compose.yml núcleo + PostgreSQL
```

Planejados: `apps/cli`, `apps/desktop` (Tauri) e `apps/android` (Kotlin, celular e Wear OS). Veja [docs/architecture.md](docs/architecture.md).

## Pré-requisitos

- Node.js 26 (`.nvmrc`)
- pnpm 12: `npm install -g pnpm@12`
- Docker com Compose

## Rodando (fish)

```fish
git clone https://github.com/gabbzin/jarvis.git
cd jarvis
pnpm install
cp .env.example .env
# edite o .env e troque a senha nas duas linhas
docker compose up -d --build
curl localhost:3000/health
```

Resposta esperada:

```json
{ "status": "ok", "version": "0.1.0", "uptimeSeconds": 4, "db": "up" }
```

Se o Postgres cair, o `/health` responde `503` com `"db": "down"` e volta sozinho quando o banco voltar.

Pra parar: `docker compose down` (os dados ficam no volume `jarvis-pgdata`).

### Problemas comuns

- **`/health` responde `503` com `"db": "down"` logo depois de trocar a senha no `.env`:** o Postgres só lê `POSTGRES_PASSWORD` na primeira vez que cria o volume. Se o volume já existe, a senha antiga continua valendo. Em ambiente de dev, recrie o volume com `docker compose down -v` (apaga os dados) e suba de novo.

## Desenvolvimento

```fish
pnpm build        # compila todos os pacotes
pnpm lint
pnpm typecheck
pnpm test         # testes unitários
pnpm format       # prettier
```

Os testes e2e do núcleo precisam de um Postgres. Com o compose rodando, ele não publica a porta do banco, então suba um temporário:

```fish
docker run -d --rm --name jarvis-pg-test -e POSTGRES_PASSWORD=jarvis -p 5432:5432 postgres:17
set -x DATABASE_URL postgres://postgres:jarvis@localhost:5432/postgres
pnpm test
docker stop jarvis-pg-test
```

Pra rodar o núcleo fora do Docker: `pnpm --filter @jarvis/core build` e depois `node apps/core/dist/main.js`, com `DATABASE_URL` definido.

## Contribuindo

Nada vai direto pra `main`. Branch nova sai da `developer`, e o PR volta pra ela em Squash, com título em Conventional Commits. O `pnpm install` ativa os hooks de `.githooks/`, que validam a mensagem de commit e rodam ESLint e Prettier nos arquivos staged. O fluxo completo, com promoção pra `main` e releases automáticos, está em [docs/fluxo-git-e-releases.md](docs/fluxo-git-e-releases.md).

## Documentação

- [Decisões de arquitetura (ADRs)](docs/adr/README.md)
- [Arquitetura](docs/architecture.md)
- [Fluxo Git e releases](docs/fluxo-git-e-releases.md)
- Planos de implementação: [`docs/superpowers/plans`](docs/superpowers/plans)
- Setup dev legado: [`tools/setup-dev`](tools/setup-dev/README.md)
- Visão, roadmap e ideias de ferramentas: Notion do projeto (documentação escrita, fora do código)

## Licença

MIT
