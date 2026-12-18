# 0009 — Monorepo e clientes

- **Status:** Aceita
- **Data:** 2026-12-18

## Contexto

O Jarvis tem um núcleo e quatro clientes (CLI, desktop, celular e relógio) que precisam compartilhar contratos e ser versionados juntos.

## Decisão

- **Monorepo pnpm + Turborepo** para o código TypeScript: `apps/core`, `apps/cli`, `apps/desktop` e `packages/contracts`.
- **CLI** em TypeScript, pra testar o loop sem depender de app.
- **Desktop** em **Tauri 2 + React**: mais leve que Electron no ThinkPad, acionado por atalho do Hyprland.
- **Android e Wear OS** em **Kotlin nativo** com Compose, num projeto Gradle só em `apps/android`, com módulos `phone`, `wear` e `shared`. O relógio fala direto com a API, sem passar pelo celular.
- **Vitest + SWC** como runner de testes em todo o TypeScript, em vez do Jest padrão do Nest.
- O projeto Android fica fora do workspace pnpm; ele consome os contratos via JSON Schema (ADR 0004).

## Consequências

- Celular e relógio compartilham o cliente da API e têm acesso direto às APIs nativas.
- Kotlin é stack nova pro dono: o celular vem antes do relógio pra aprender no app maior.
- Um runner de testes só no TypeScript.
