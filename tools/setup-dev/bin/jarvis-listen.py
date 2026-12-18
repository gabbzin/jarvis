#!/usr/bin/env python3
"""
jarvis-listen — ativação por voz estilo Alexa.
Fique ouvindo o microfone e quando ouvir "jarvis" + ("iniciar"|"setup"|"começar")
executa o script `jarvis`.

Uso rápido (sem rebuild, teste imediato):
  nix-shell -p python3 python3Packages.SpeechRecognition python3Packages.pyaudio espeak-ng mpv --run "python ~/.local/bin/jarvis-listen.py"

Depois, para modo permanente, adicione os pacotes no packages.nix
e rode `rebuild`.

Dica mic (PipeWire): teste com `arecord -l` e ajuste o input no pwvucontrol.
"""
import shutil
import subprocess
import sys

TRIGGER_WORD = "jarvis"
ACTION_WORDS = ("iniciar", "setup", "começar", "comecar", "start", "dev", "trabalhar")

JARVIS_BIN = shutil.which("jarvis") or f"{__import__('os').path.expanduser('~')}/.local/bin/jarvis"

def run_jarvis():
    print("🎙️  Comando aceito, senhor. Iniciando setup...")
    subprocess.Popen([JARVIS_BIN])

def listen_loop():
    try:
        import speech_recognition as sr
    except ImportError:
        print("Falta SpeechRecognition. Rode com:")
        print("  nix-shell -p python3 python3Packages.SpeechRecognition python3Packages.pyaudio --run \"python ~/.local/bin/jarvis-listen.py\"")
        sys.exit(1)

    r = sr.Recognizer()
    try:
        mic = sr.Microphone()
    except Exception as e:
        print(f"Microfone não encontrado: {e}")
        print("Confira `arecord -l` e o pwvucontrol (PipeWire).")
        sys.exit(1)

    with mic as source:
        r.adjust_for_ambient_noise(source, duration=1)
    print(f"🤖 Dizendo '{TRIGGER_WORD}... iniciar setup' eu abro tudo. Ctrl+C para sair.")

    while True:
        with mic as source:
            print("🎧 ouvindo...", end="\r")
            audio = r.listen(source, timeout=None, phrase_time_limit=5)
        try:
            # pt-BR primeiro, fallback en-US
            text = ""
            try:
                text = r.recognize_google(audio, language="pt-BR")
            except Exception:
                text = r.recognize_google(audio, language="en-US")
            print(f"ouvi: {text}")
            low = text.lower()
            if TRIGGER_WORD in low and any(w in low for w in ACTION_WORDS):
                run_jarvis()
            elif TRIGGER_WORD in low:
                print("Sim, senhor? Diga 'jarvis iniciar setup'.")
        except Exception:
            # ruído / não entendeu — só continua ouvindo
            continue

if __name__ == "__main__":
    try:
        listen_loop()
    except KeyboardInterrupt:
        print("\nJARVIS em standby.")
