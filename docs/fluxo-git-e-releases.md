# Fluxo Git, branches de épico e releases

Guia do fluxo de trabalho Git do Jarvis. É o mesmo fluxo usado no Axon, adaptado pra este monorepo. A decisão está na [ADR 0011](adr/0011-fluxo-git-developer-main.md).

## 1. Resumo em 30 segundos

1. Trabalho novo sai da `developer` numa branch `feat/*`, `fix/*`, `refactor/*`, `docs/*`, `ci/*` ou `chore/*` e volta pra ela por PR, em **Squash**.
2. O **título do PR** vira a mensagem do commit na `developer` e precisa seguir [Conventional Commits](#4-conventional-commits-e-títulos-de-pr) (`feat(core): #12 ...`). O hook local `.githooks/commit-msg` e o check `PR Title` garantem isso.
3. Uma iniciativa de vários PRs que não podem entrar pela metade usa uma branch **`epic/*`** ([seção 3](#3-branches-de-épico-epic)).
4. A cada push na `developer`, o workflow `promote` abre ou atualiza o PR `chore: promove developer para main`, com o resumo por categoria e a **prévia da próxima versão**. Ele **não** faz merge sozinho.
5. Depois de validar na `developer`, o dono faz o **Merge commit** do PR de promoção na `main`. O workflow `release` cria a **tag SemVer**, publica o **GitHub Release** e **fecha as issues** entregues.
6. Correção urgente: **`hotfix/*`** a partir da `main` ([seção 5](#5-hotfix)), com back-merge pra `developer`.

## 2. Topologia das branches

| Branch                                                       | Origem      | Destino                   | Merge            | Para quê                                                                                 |
| :----------------------------------------------------------- | :---------- | :------------------------ | :--------------- | :--------------------------------------------------------------------------------------- |
| `main`                                                       | —           | —                         | **Merge commit** | Versão estável. Só recebe o PR de promoção ou uma `hotfix/*`. Cada merge pode gerar tag. |
| `developer`                                                  | `main`      | `main` (via promoção)     | **Squash**       | Integração. Todo PR comum entra aqui.                                                    |
| `feat/*`, `fix/*`, `refactor/*`, `docs/*`, `ci/*`, `chore/*` | `developer` | `developer` (ou `epic/*`) | Squash           | Trabalho do dia a dia, uma branch por issue (`feat/12-pipeline-de-voz`).                 |
| `epic/<nome>`                                                | `developer` | `developer`               | Squash           | Iniciativa de vários PRs interdependentes.                                               |
| `hotfix/<nome>`                                              | `main`      | `main`                    | **Merge commit** | Correção urgente.                                                                        |

Por que a `developer` é só Squash: cada PR vira **um** commit com o título do PR. Esse histórico linear e padronizado alimenta o resumo da promoção e o cálculo da versão. Por que a `main` é só Merge commit: o histórico da `developer` chega inteiro, e o `promote` e o `release` conseguem comparar `main...developer`.

## 3. Branches de épico (`epic/*`)

Use quando há **vários PRs interdependentes que não devem entrar pela metade** na `developer`, por exemplo uma etapa inteira da Fase 1 dividida em vários PRs. Feature pequena ou urgente vai direto pra `developer`.

1. Crie a partir da `developer` atualizada:
   ```fish
   git fetch origin; and git checkout -b epic/voz origin/developer
   git push -u origin epic/voz
   ```
2. Cada sub-PR aponta pro épico (`--base epic/voz`), em Squash. O `Closes #N` num sub-PR **não fecha** a issue (o merge não é na branch padrão), só documenta.
3. Sincronize com a `developer` sempre que ela receber algo de que o épico dependa.
4. O PR final `epic/<nome>` → `developer` precisa **listar no corpo** todos os `Closes #N` e todos os `Sub-PR #N`, porque o squash grava só o título.

## 4. Conventional Commits e títulos de PR

```
tipo(escopo opcional)!: #N descrição curta no imperativo
```

- `tipo` em minúsculas; `escopo` opcional (`core`, `contracts`, `cli`, `desktop`, `android`, `infra`, `ci`, `docs`, `tools`); `!` marca **breaking change**; descrição com pelo menos 3 caracteres, em português.
- Regex única, usada no hook e no check `PR Title`:

```
^(feat|fix|perf|refactor|docs|style|test|build|ci|chore|revert)(\([a-z0-9._/-]+\))?!?: .{3,}$
```

| Tipo                                            | Quando usar                                    | Efeito na versão |
| :---------------------------------------------- | :--------------------------------------------- | :--------------- |
| `feat`                                          | Funcionalidade nova                            | `minor`          |
| `fix`, `perf`, `refactor`, `revert`             | Correção, desempenho, reestruturação, reversão | `patch`          |
| `docs`, `style`, `test`, `build`, `ci`, `chore` | Sem mudança de comportamento                   | sem tag          |

Breaking change: `!` depois do tipo/escopo ou `BREAKING CHANGE:` no corpo. Em `0.x` ele sobe só a **minor**.

| Camada            | Onde                             | O que faz                                                                                           |
| :---------------- | :------------------------------- | :-------------------------------------------------------------------------------------------------- |
| Hook `commit-msg` | `.githooks/commit-msg`           | Valida a 1ª linha do commit. Libera `Merge `, `Revert "`, `fixup! ` e `squash! `. Só `sh` e `grep`. |
| Hook `pre-commit` | `.githooks/pre-commit`           | Roda o `lint-staged` da raiz: ESLint e Prettier nos arquivos staged.                                |
| Check `PR Title`  | `.github/workflows/pr-title.yml` | Valida o título do PR. Roda de novo quando o título é editado.                                      |

Os hooks são ativados por `git config core.hooksPath .githooks`, que o `prepare` do `package.json` roda no `pnpm install`.

## 5. Hotfix

1. Nasce da `main`: `git fetch origin; and git checkout -b hotfix/nome origin/main`
2. PR direto pra `main`, título Conventional Commits e `Closes #N` no corpo. O check `Origem` libera `hotfix/*`. Merge em **Merge commit**.
3. O `release` gera a tag `patch` e fecha as issues.
4. **Back-merge obrigatório** `main` → `developer` logo em seguida (`chore: back-merge da main na developer`), em Squash.

## 6. Configuração no GitHub

| Item                               | `developer`                                 | `main`                     |
| :--------------------------------- | :------------------------------------------ | :------------------------- |
| Merge permitido                    | **Só Squash**                               | **Só Merge commit**        |
| Checks exigidos                    | `CI`, `PR Title`                            | `CI`, `Origem`, `PR Title` |
| Push direto, force-push e exclusão | Bloqueados                                  | Bloqueados                 |
| Quem mergeia                       | O dono (agentes não fazem merge sem pedido) | O dono, manualmente        |

- Rulesets: `developer`, `main` e `nunca apagar main e developer` (este último sem bypass). Eles ficam versionados em `.github/rulesets/` e são aplicados, junto com as configurações de merge, por `./scripts/github-protecoes.sh` (precisa do `gh` com permissão de admin; é idempotente). Mudou uma regra? Edite o JSON e rode o script de novo.
- O papel **Repository Admin** pode passar por cima dos rulesets `developer` e `main`, mas o fluxo normal passa pelos checks.
- Merge por rebase desligado. "Apagar a branch ao mergear" e auto-merge ligados.
- O PR de promoção é aberto pelo token do Actions, e eventos desse token não disparam novos workflows. Os checks `PR Title` e `Origem` podem ficar pendentes nele; como o merge é manual, use o override de admin.

## 7. Promoção e releases

**Promoção (`promote.yml`).** A cada push na `developer`, compara `main...developer` e abre ou atualiza o PR de promoção com: resumo por categoria (✨ Features, 🐛 Correções, ♻️ Refatorações e Performance, 🔧 Manutenção e Documentação), prévia da próxima versão e as issues que fecham ao mergear. Não faz merge nem fecha issues.

**Release (`release.yml`).** A cada push na `main`:

| Ordem | Condição                                                  | Resultado                                            |
| :---- | :-------------------------------------------------------- | :--------------------------------------------------- |
| 1     | Label `release:skip` no PR                                | Sem tag                                              |
| 2     | Label `release:major`, `release:minor` ou `release:patch` | Força o bump (`release:major` leva `0.x` a `v1.0.0`) |
| 3     | Breaking change                                           | `0.x`: minor; `v1.0.0` em diante: major              |
| 4     | Algum `feat`                                              | minor                                                |
| 5     | Algum `fix`, `perf`, `refactor` ou `revert`               | patch                                                |
| 6     | Só `chore`, `docs`, `ci`, `test`, `style`, `build`        | Sem tag                                              |

Cria a tag anotada `vX.Y.Z`, publica o GitHub Release com notas geradas e fecha as issues abertas citadas com `Closes/Fixes/Resolves/Fecha/Corrige #N`. Sem nenhuma tag ainda, a base é `v0.0.0`, então a primeira promoção com `feat` vira **`v0.1.0`**. A `v1.0.0` fica reservada pro fim da Fase 1.

Disparo manual: Actions → release → Run workflow, com `bump` (`auto`, `patch`, `minor`, `major`).

## 8. Checklist rápido

- [ ] Branch a partir da `developer` (ou da `main`, no hotfix; ou da `epic/*`, num sub-PR)
- [ ] Commits e título do PR em Conventional Commits
- [ ] `Closes #N` em inglês no corpo, uma issue por linha
- [ ] PR pra `developer` (Squash); promoção e hotfix pra `main` (Merge commit)
- [ ] Hotfix: back-merge `main` → `developer`
