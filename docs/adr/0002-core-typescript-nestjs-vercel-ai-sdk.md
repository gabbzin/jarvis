# 0002 — Core em TypeScript com NestJS e Vercel AI SDK

- **Status:** Aceita
- **Data:** 2026-12-18

## Contexto

O núcleo precisa ser tipado, fácil de empacotar em Docker e capaz de alternar entre modelos na nuvem e locais. Foram consideradas três opções de framework: NestJS no Node, Elysia no Bun e Axum no Rust (Hono e Fastify puro também apareceram nas notas).

Numa conversa por voz, quase toda a latência vem da transcrição, do modelo e da síntese, que são chamadas externas. O framework pesa pouco no tempo total.

## Decisão

- Node.js 26 + TypeScript com **NestJS**, usando o adapter **Fastify** por baixo.
- **Vercel AI SDK** como camada de modelos (streaming, tool calling, multi-modelo), usado como implementação das portas do núcleo.
- Modelos: **Gemini** como padrão (tier grátis), **Claude** e **Ollama** local (ex.: DeepSeek-R1, Llama 3.1) prontos pra plugar.
- TypeScript fixado em `~6.0` porque o `typescript-eslint` e o CLI do Nest ainda não suportam o TS 7.

## Consequências

- É a stack do dia a dia do dono, e a injeção de dependência do Nest encaixa direto em ports & adapters.
- Vercel AI SDK, SDK oficial de MCP em TS e contratos em Zod funcionam sem adaptação. Em Rust seria preciso trocar por crates como `rig` e `rmcp`.
- O Elysia teria como maior ganho os tipos ponta a ponta com o Eden, que pouco ajudam aqui porque os apps móveis são Kotlin.
- Reavaliar o framework só se o núcleo virar gargalo de latência medido.
