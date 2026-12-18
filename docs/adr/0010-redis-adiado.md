# 0010 — Redis adiado pra Fase 2

- **Status:** Aceita
- **Data:** 2026-12-18

## Contexto

As notas originais previam Redis para eventos, cache e estado efêmero. Na Fase 1 não há eventos entre dispositivos nem notificações proativas.

## Decisão

A Fase 1 usa só **PostgreSQL**. O Redis entra na Fase 2, junto com o barramento de eventos e a proatividade.

## Consequências

- Um serviço a menos pra rodar e manter no notebook.
- Quando o Redis entrar, ele ganha uma ADR própria descrevendo o barramento de eventos.
