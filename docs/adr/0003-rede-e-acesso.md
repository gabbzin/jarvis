# 0003 — Rede e acesso

- **Status:** Aceita
- **Data:** 2026-12-18

## Contexto

O Jarvis vai controlar o ThinkPad e conversar com o celular e o relógio. Só o dono pode usar a API. O núcleo começa no notebook (ADR 0006), que não tem IP público, e depois vai pra uma VPS.

## Decisão

- **Login por dispositivo é obrigatório.** Toda rota e o WebSocket exigem token; a única rota pública é `GET /health`, que não expõe nada sensível. Cada dispositivo tem o próprio refresh token e pode ser revogado sozinho. Dispositivos novos entram por pareamento (código curto ou QR gerado por um dispositivo já logado), o que resolve o login no relógio.
- **Tailscale é o caminho de acesso** enquanto o núcleo roda no notebook. Na VPS ele fica opcional (Tailscale ou HTTPS com Caddy e só a porta da API aberta). Tailscale nunca substitui o login.
- No compose, o núcleo publica a porta só em `127.0.0.1` e o Postgres não publica porta nenhuma.
- O agente local do desktop (Fase 2) roda como serviço **systemd** no NixOS, sem terminal exposto.

## Consequências

- A superfície de ataque é pequena, e a segurança não depende só da rede.
- Migrar pra VPS não muda o modelo de autenticação.
- Nada de porta aberta no roteador de casa.
