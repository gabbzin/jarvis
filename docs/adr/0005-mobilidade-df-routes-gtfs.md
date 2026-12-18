# 0005 — Mobilidade DF com Google Routes API e fallback GTFS

- **Status:** Proposta
- **Data:** 2026-12-18

## Contexto

Consultar rotas e horários de ônibus em Brasília é um dos usos mais práticos do Jarvis. É uma ferramenta da Fase 2, ainda em discussão no banco de ideias.

## Decisão

Usar a **Google Routes API** (`TRANSIT`) como fonte principal e avaliar os dados abertos **GTFS** como alternativa se a API tiver restrição técnica ou de custo.

## Consequências

- Entrega rápida quando a ferramenta entrar, com plano de contingência pra ter autonomia de dados.
- Custo e quota da Routes API precisam ser confirmados antes de virar `Aceita`, por causa do orçamento zero.
