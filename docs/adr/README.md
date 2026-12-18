# Decisões de Arquitetura (ADRs)

Toda decisão que muda como o Jarvis é construído vira uma ADR aqui, no mesmo PR da mudança. As ADRs vivem só no repositório; o Notion guarda a documentação escrita (visão, planos, ideias).

| ADR                                                  | Título                                         | Status   |
| ---------------------------------------------------- | ---------------------------------------------- | -------- |
| [0001](0001-construir-do-zero.md)                    | Construir do zero                              | Aceita   |
| [0002](0002-core-typescript-nestjs-vercel-ai-sdk.md) | Core em TypeScript com NestJS e Vercel AI SDK  | Aceita   |
| [0003](0003-rede-e-acesso.md)                        | Rede e acesso                                  | Aceita   |
| [0004](0004-contratos-de-borda.md)                   | Contratos de borda e respostas por dispositivo | Aceita   |
| [0005](0005-mobilidade-df-routes-gtfs.md)            | Mobilidade DF com Routes API e fallback GTFS   | Proposta |
| [0006](0006-core-em-docker-no-notebook.md)           | Core em Docker no notebook, portável pra VPS   | Aceita   |
| [0007](0007-apertar-pra-falar.md)                    | Apertar pra falar; wake word depois            | Aceita   |
| [0008](0008-pipeline-de-voz.md)                      | Voz em pipeline STT → LLM → TTS                | Aceita   |
| [0009](0009-monorepo-e-clientes.md)                  | Monorepo e clientes                            | Aceita   |
| [0010](0010-redis-adiado.md)                         | Redis adiado pra Fase 2                        | Aceita   |

## Template

Copie pra `NNNN-titulo-curto.md`, com o próximo número livre.

```markdown
# NNNN — Título da decisão

- **Status:** Proposta | Aceita | Substituída por NNNN
- **Data:** AAAA-MM-DD

## Contexto

Qual problema ou dúvida motivou a decisão.

## Decisão

O que foi escolhido.

## Consequências

Trade-offs, ganhos e riscos aceitos.
```
