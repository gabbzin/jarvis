# 0001 — Construir do zero

- **Status:** Aceita
- **Data:** 2026-12-18

## Contexto

Existem assistentes abertos que fazem parte do que o Jarvis quer, como o [OpenJarvis](https://github.com/open-jarvis/OpenJarvis) (Stanford) e o [OpenUltron](https://github.com/codeWithNitish01/OpenUltron). Os dois são em Python e focados em rodar tudo num PC só. O Jarvis precisa conectar ThinkPad (NixOS + Hyprland), Galaxy S24 e Galaxy Watch 7, e é também um projeto autoral pro portfólio.

## Decisão

Construir o Jarvis do zero, com orquestração própria de modelos, voz e contexto, sem fork nem framework de agentes pronto. As referências servem de inspiração.

## Consequências

- Controle total sobre o fluxo de eventos, os contratos e as integrações com NixOS/Hyprland e com o ecossistema Samsung.
- Nenhuma abstração herdada que não se encaixe no modelo multi-dispositivo.
- Exige disciplina pra manter o MVP enxuto: cada fase tem escopo fechado no Roadmap.
