# 0008 — Voz em pipeline STT → LLM → TTS

- **Status:** Aceita
- **Data:** 2026-12-18

## Contexto

A voz é o diferencial da Fase 1. Foram consideradas três abordagens: (A) pipeline em peças, (B) voz nativa ponta a ponta com a Gemini Live API, (C) híbrido.

## Decisão

Começar com **A** e evoluir pra **C**:

- O núcleo define as portas `SttProvider`, `LlmProvider` e `TtsProvider`. Cada provedor é um adapter.
- Provedores iniciais (tier grátis ou local): STT com Whisper (Groq ou whisper.cpp local), LLM via Vercel AI SDK com Gemini, TTS com Piper local (voz pt-BR). Os limites dos tiers grátis são confirmados na etapa 3.
- A resposta volta em streaming (texto e áudio).
- Na Fase 3, a Gemini Live API entra como um modo extra de conversa em tempo real.

## Consequências

- Qualquer peça pode ser trocada sem mexer no resto, e o roteamento multi-modelo continua possível.
- Latência estimada de 1,5 a 3 s, aceitável pra apertar pra falar. Piper e whisper.cpp na CPU do ThinkPad precisam ser medidos.
- Sem interrupção no meio da fala até o modo Live.
