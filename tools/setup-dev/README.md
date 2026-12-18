# JARVIS — setup dev estilo Homem de Ferro

> Ferramenta legada, anterior ao monorepo. Vai virar parte do Controle do Desktop na Fase 2.

Um comando que abre seu setup dev (editor, browser, terminal, música)
com trilha instrumental, voz de entrada/saída e ativação por voz push-to-talk.
Testado no NixOS + Hyprland (Caelestia), mas os scripts são bash/python
e adaptáveis a qualquer distro.

> **Aviso legal:** não acompanha nenhum áudio. Coloque seus próprios
> `.mp3` em `~/Music/` (ex: um cover instrumental). Nunca commite
> áudios com copyright nem chaves SSH.

## Estrutura

```
bin/
  jarvis            # abre tudo: música 60s + voz + apps nos workspaces
  jarvis-push       # wrapper push-to-talk (usa nix-shell se faltar lib)
  jarvis-push.py    # escuta UMA frase e dispara o jarvis
  jarvis-listen.py  # escuta contínua estilo Alexa (opcional)
  jarvis-mic-test   # diagnostica microfone (PipeWire)
```

## Dependências

- `mpv` (trilha + falas), `espeak-ng` (fallback de voz), `libnotify`
- Python 3 com `SpeechRecognition` + `pyaudio` (só p/ voz)
- `code`, `brave`, `spotify`, `kitty` (troque pelos seus apps no `bin/jarvis`)

NixOS (home-manager):

```nix
home.packages = with pkgs; [
  espeak-ng
  mpv
  libnotify
  (python3.withPackages (ps: with ps; [ speechrecognition pyaudio ]))
];
```

Outras distros:

```bash
# Debian/Ubuntu
sudo apt install mpv espeak-ng portaudio19-dev && pip install SpeechRecognition pyaudio
```

## Áudios (`~/Music/`)

| Arquivo | Quando toca |
|---|---|
| Qualquer `*.mp3` (ex: instrumental) | fundo, 60s em volume cheio |
| `Inicia-sys.mp3` | voz de entrada (~3s) |
| `finaliza-sys.mp3` | voz de saída (~4s) |

Sem os dois últimos, o script usa `espeak-ng` como fallback.
Gere os seus com qualquer TTS (ex: ElevenLabs) e salve nesses nomes.

## Instalação

```fish
git clone <seu-repo> ~/GitHub/jarvis
# opcao A: PATH (fish)
fish_add_path ~/GitHub/jarvis/tools/setup-dev/bin
# opcao B: symlink
ln -s ~/GitHub/jarvis/tools/setup-dev/bin/* ~/.local/bin/
```

## Uso

```bash
jarvis              # sequência completa
jarvis --no-music   # sem trilha
jarvis --no-voice   # sem falas
jarvis --quiet      # silencioso
jarvis-push         # push-to-talk: fale "iniciar setup"
jarvis-mic-test     # testa microfone
```

Ordem de abertura: editor (ws1) → browser (ws2) → terminal (ws3, com
`fastfetch -c examples/24`) → Spotify (vai sozinho pro `special:music`
no Caelestia) → foco volta pro ws1. Delay de 2s entre cada app.

Variáveis úteis do `jarvis-push.py`: `JARVIS_MIC=<indice>` fixa o
microfone (veja índices com o teste inline no README original).

## Hyprland

Genérico:

```
bind = SUPER, J, exec, /caminho/para/jarvis
bind = SUPER SHIFT, J, exec, /caminho/para/jarvis-push
```

Caelestia (lua, `hypr-user.lua`):

```lua
hl.bind("SUPER + J", hl.dsp.exec_cmd("/caminho/para/jarvis"))
hl.bind("SUPER + SHIFT + J", hl.dsp.exec_cmd("/caminho/para/jarvis-push"))
```

O script posiciona via `hl.dsp.exec_cmd(cmd, { workspace = "N" })`
(igual ao `place_apps` do Caelestia) — sem window rule permanente,
então depois de aberto você move as janelas livremente.

### Tecla Copilot (ThinkPad)

Ela emite `SUPER+SHIFT+XF86Assistant` (confirmado com `wev`).
Opcional no Caelestia:

```lua
hl.bind("SUPER + SHIFT + XF86Assistant", hl.dsp.exec_cmd("/caminho/para/jarvis"))
hl.bind("SUPER + SHIFT + ALT + XF86Assistant", hl.dsp.exec_cmd("/caminho/para/jarvis-push"))
```

Descubra a sua com `wev` (pacote `wev`) e adapte.

## Como funciona a voz

Sem modelo local: `SpeechRecognition` captura via `PyAudio` e reconhece
com a API online do Google (`pt-BR`, fallback `en-US`). Precisa de
internet. Palavras de ação: iniciar, setup, dev, jarvis, stark, etc.
Para offline, troque por `Vosk` ou `faster-whisper`.

## Licença

MIT — use, modifique e compartilhe à vontade.
