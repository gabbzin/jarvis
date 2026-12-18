# 0007 — Apertar pra falar; wake word depois

- **Status:** Aceita
- **Data:** 2026-12-18

## Contexto

Falar "Jarvis" e ele acordar sozinho exige microfone ligado o tempo todo. No notebook isso é viável offline; no celular gasta bateria e o Android limita apps ouvindo em segundo plano; no relógio é praticamente inviável.

## Decisão

Na Fase 1, todos os dispositivos usam **apertar pra falar**: atalho no Hyprland, botão ou widget no celular, botão ou tile no relógio. A wake word entra por último, **só no notebook** e offline.

## Consequências

- Simples, confiável e sem custo de bateria.
- A experiência "mãos livres" fica restrita ao notebook.
