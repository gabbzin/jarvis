# 0004 — Contratos de borda e respostas por dispositivo

- **Status:** Aceita
- **Data:** 2026-12-18

## Contexto

CLI, desktop, Android e Wear OS usam o mesmo núcleo, cada um com restrições diferentes de tela e interação. Parte dos clientes é TypeScript e parte é Kotlin.

## Decisão

- Todos os contratos (HTTP e mensagens do WebSocket) ficam em `packages/contracts`, como schemas **Zod**, validados no núcleo e nos clientes TS.
- Os clientes Kotlin seguem os mesmos contratos exportados como **JSON Schema** a partir do Zod.
- O núcleo sabe de qual dispositivo veio cada pedido e adapta a resposta (ex.: resumo curto no relógio, completa no celular e no desktop).

## Consequências

- Núcleo e clientes evoluem separados sem quebrar uns aos outros.
- Uma mudança de contrato é um PR em `packages/contracts`, visível pra todos os clientes.
