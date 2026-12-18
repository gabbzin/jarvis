# Regras do projeto Jarvis

- Toda decisão nova de arquitetura vira uma ADR em `docs/adr` no mesmo PR, com o próximo número livre e o template de `docs/adr/README.md`. Atualize a tabela do índice.
- As ADRs vivem só aqui. O Notion é documentação escrita (visão, roadmap, ideias) e não espelha ADR.
- Se uma mudança altera como o projeto roda, atualize o `README.md` no mesmo commit.
- Comandos de shell na documentação precisam funcionar no fish (`set -x VAR valor`, `fish_add_path`), nunca `export VAR=valor`.
- Nunca commite segredos: só `.env.example`.
- TypeScript strict em todos os pacotes. Contratos entre núcleo e clientes ficam em `packages/contracts` (Zod).
- Testes com Vitest. Rode `pnpm format:check && pnpm lint && pnpm typecheck && pnpm test` antes de abrir PR.
- Textos de documentação em português.
- Fluxo Git: [docs/fluxo-git-e-releases.md](docs/fluxo-git-e-releases.md). Branch nova sai da `developer` e o PR volta pra `developer` (Squash). PR pra `main` só da `developer` ou de `hotfix/*`. Nunca faça merge sem pedido do dono.
- Commits e títulos de PR em Conventional Commits, descrição em português (`feat(core): #12 pipeline de voz`).
