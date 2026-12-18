#!/usr/bin/env bash
# Aplica no GitHub as proteções do fluxo developer -> main (docs/fluxo-git-e-releases.md, ADR 0011):
# configurações de merge do repositório e os rulesets versionados em .github/rulesets/.
# Idempotente: atualiza um ruleset que já existe com o mesmo nome em vez de duplicar.
# Requer o gh autenticado com permissão de admin no repositório.
# Uso (fish ou bash): ./scripts/github-protecoes.sh [owner/repo]
set -euo pipefail

repo="${1:-gabbzin/jarvis}"
raiz=$(git rev-parse --show-toplevel)

echo "Configurações de merge em $repo"
gh api -X PATCH "repos/$repo" \
  -F allow_squash_merge=true \
  -F allow_merge_commit=true \
  -F allow_rebase_merge=false \
  -F allow_auto_merge=true \
  -F delete_branch_on_merge=true \
  -f squash_merge_commit_title=PR_TITLE \
  -f squash_merge_commit_message=BLANK \
  --jq '"  squash=\(.allow_squash_merge) merge=\(.allow_merge_commit) rebase=\(.allow_rebase_merge) apagar-branch=\(.delete_branch_on_merge)"'

# O promote.yml precisa abrir PR com o GITHUB_TOKEN.
gh api -X PUT "repos/$repo/actions/permissions/workflow" \
  -f default_workflow_permissions=read \
  -F can_approve_pull_request_reviews=true > /dev/null
echo "  Actions: token só leitura por padrão, pode abrir PRs"

for arquivo in "$raiz"/.github/rulesets/*.json; do
  nome=$(jq -r .name "$arquivo")
  id=$(gh api "repos/$repo/rulesets" --jq ".[] | select(.name == \"$nome\") | .id" | head -n 1)
  if [ -n "$id" ]; then
    gh api -X PUT "repos/$repo/rulesets/$id" --input "$arquivo" > /dev/null
    echo "Ruleset atualizado: $nome"
  else
    gh api -X POST "repos/$repo/rulesets" --input "$arquivo" > /dev/null
    echo "Ruleset criado: $nome"
  fi
done
