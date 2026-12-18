#!/usr/bin/env python3
"""
jarvis-push — push-to-talk, escuta UMA frase e sai.
Uso: SUPER+SHIFT+J -> fala "iniciar setup" -> abre tudo.

Leniente de propósito: como você já apertou o botão,
basta dizer "iniciar", "setup", "dev" ou "jarvis".
"""
import shutil
import subprocess
import sys
import os

JARVIS_BIN = shutil.which("jarvis") or os.path.expanduser("~/.local/bin/jarvis")

def notify(msg):
    if shutil.which("notify-send"):
        subprocess.run(["notify-send", "-a", "JARVIS", "-t", "3000", msg],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def run_jarvis():
    notify("Protocolo Stark iniciado")
    subprocess.Popen([JARVIS_BIN])

def main():
    try:
        import speech_recognition as sr
    except ImportError:
        notify("Falta SpeechRecognition — rode rebuild")
        print("Falta SpeechRecognition. Após `rebuild` vai funcionar direto.")
        print("Teste agora: nix-shell -p python3Packages.speechrecognition python3Packages.pyaudio --run 'python ~/.local/bin/jarvis-push.py'")
        sys.exit(1)

    r = sr.Recognizer()
    # Sensibilidade: padrão 300 é surdo pra mic de notebook longe.
    # 120-180 pega voz normal a 50cm sem pegar tanto ruído.
    r.dynamic_energy_threshold = True
    r.energy_threshold = 150
    r.pause_threshold = 0.8
    r.operation_timeout = 10
    # Permite fixar o mic: JARVIS_MIC=2 jarvis-push (veja índice com jarvis-mic-test)
    mic_index = None
    if os.environ.get("JARVIS_MIC", "").strip().lstrip("-").isdigit():
        mic_index = int(os.environ["JARVIS_MIC"])
    try:
        mic = sr.Microphone(device_index=mic_index) if mic_index is not None else sr.Microphone()
    except Exception as e:
        notify("Microfone não encontrado")
        print(f"Mic erro: {e} — confira pwvucontrol")
        sys.exit(1)

    notify("Ouvindo... fale agora (10s)")
    print("🎙️  Fale agora (ex: 'iniciar setup')...")
    print(f"threshold inicial: {r.energy_threshold}")
    audio = None
    try:
        with mic as source:
            # 1s calibrando o ruído da sala — fica quieto nesse 1s
            r.adjust_for_ambient_noise(source, duration=1.0)
            print(f"threshold calibrado: {r.energy_threshold:.0f} — pode falar!")
            # Se calibrou absurdo (>800), o ambiente tá barulhento ou o mic tá com ganho estourado.
            # Trava em 400 pra voz conseguir passar.
            if r.energy_threshold > 800:
                print(f"threshold {r.energy_threshold:.0f} alto demais, travando em 400. Chega perto do mic.")
                r.energy_threshold = 400
            audio = r.listen(source, timeout=10, phrase_time_limit=8)
    except sr.WaitTimeoutError:
        notify("Não ouvi nada — fale mais alto/perto")
        print("Timeout: nenhum som acima do threshold em 10s.")
        print("Rode `jarvis-mic-test` pra ver se o mic capta.")
        return
    except Exception as e:
        notify("Erro no mic")
        print(f"Erro listen: {e}")
        return

    try:
        text = ""
        try:
            text = r.recognize_google(audio, language="pt-BR")
        except Exception:
            text = r.recognize_google(audio, language="en-US")
        print(f"ouvi: {text}")
        low = text.lower()
        # Push-to-talk = leniente: qualquer palavra de ação vale
        actions = ("iniciar", "inicia", "setup", "começar", "comecar",
                   "start", "dev", "trabalhar", "vai", "jarvis", "stark")
        if any(w in low for w in actions):
            run_jarvis()
        else:
            notify(f"Não entendi: {text}")
            print(f"Ignorado: {text}")
    except Exception:
        notify("Não entendi — tente de novo")
        print("Não entendi o áudio.")

if __name__ == "__main__":
    main()
