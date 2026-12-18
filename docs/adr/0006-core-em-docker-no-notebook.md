# 0006 — Core em Docker no notebook, portável pra VPS

- **Status:** Aceita
- **Data:** 2026-12-18

## Contexto

Não há orçamento pra uma VPS agora. O núcleo precisa rodar já, e a migração futura não pode exigir reescrita.

## Decisão

O núcleo e o PostgreSQL rodam via **Docker Compose** no ThinkPad. Toda configuração vem de variáveis de ambiente (`.env`, nunca commitado). Migrar pra VPS é mover o compose e o `.env`.

## Consequências

- Custo zero na Fase 1.
- Com o notebook desligado, celular e relógio ficam sem Jarvis. Aceito até a migração pra VPS (Fase 3).
- O ambiente de desenvolvimento e o de "produção" são o mesmo compose.
