<!--
O título do PR segue Conventional Commits (o check "PR Title" valida): tipo(escopo opcional): #N descrição
Ex.: feat(core): #12 pipeline de voz · fix(contracts): corrige schema · feat!: altera o protocolo do WebSocket
Escopos úteis: core, contracts, cli, desktop, android, infra, ci, docs, tools.
-->

## Resumo

<!-- O que muda e por quê, em poucas linhas. -->

## Issues vinculadas

<!-- Uma por linha, em inglês: só "Closes #N" fecha a issue (no PR para a main). Sem issue: Relacionado a #N. -->

Closes #

## Onde mexe

- [ ] `apps/core`
- [ ] `packages/contracts`
- [ ] Clientes (`apps/cli`, `apps/desktop`, `apps/android`)
- [ ] Infra (`docker-compose.yml`, `Dockerfile`, `.env.example`)
- [ ] CI / docs / `tools/`

## Tipo de mudança

- [ ] `feat`: funcionalidade nova (bump `minor`)
- [ ] `fix`: correção de bug (bump `patch`)
- [ ] `perf` / `refactor`: sem mudança de comportamento (bump `patch`)
- [ ] `docs` / `test` / `ci` / `build` / `chore` / `style`: sem versão nova
- [ ] **Breaking change** (`!` no título ou `BREAKING CHANGE:` no corpo)

## Checklist

- [ ] `pnpm format:check && pnpm lint && pnpm typecheck && pnpm test` passam
- [ ] Teve decisão de arquitetura: ADR nova em `docs/adr` e índice atualizado
- [ ] Mudou como o projeto roda: `README.md` atualizado (comandos em fish)
- [ ] Mudou contrato: `packages/contracts` atualizado e clientes conferidos
- [ ] Textos e docs em pt-BR
- [ ] **PR de épico (`epic/*` → `developer`):** o corpo lista todos os `Closes #N` e os sub-PRs (`Sub-PR #N`)
