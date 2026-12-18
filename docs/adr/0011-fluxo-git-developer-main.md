# 0011 — Fluxo Git com developer e main

- **Status:** Aceita
- **Data:** 2026-12-18

## Contexto

O dono já usa no Axon um fluxo com branch de integração, proteções no GitHub e versionamento automático, e quer o mesmo no Jarvis: nada vai direto pra `main`, e PR pra `main` só sai da branch de integração.

## Decisão

Replicar o fluxo do Axon, descrito em [`docs/fluxo-git-e-releases.md`](../fluxo-git-e-releases.md):

- `developer` como branch de integração (Squash) e `main` como branch estável (Merge commit), protegidas por rulesets.
- PR pra `main` só da `developer` ou de `hotfix/*` (check `Origem`).
- Conventional Commits em português nos commits e títulos de PR, garantidos por `.githooks/` e pelo check `PR Title`.
- `promote.yml` abre o PR de promoção; `release.yml` gera tag SemVer, GitHub Release e fecha as issues.
- Dependabot abrindo PRs pra `developer`, agrupados, com 1 dia de espera após a publicação.

## Consequências

- Mesmo fluxo nos dois projetos do dono, sem reaprender.
- O CHANGELOG fica nos GitHub Releases, sem arquivo `CHANGELOG.md` mantido à mão.
- Todo trabalho passa por dois PRs até a `main` (feature → `developer` → promoção). O custo é aceito em troca do histórico limpo e do versionamento automático.
