from vosk import Model, KaldiRecognizer
import pyaudio
import json

import sys
sys.stdout.reconfigure(encoding='utf-8')
print(pyaudio.__version__)

# Charger le modèle
model = Model("models/vosk-model-small-fr-0.22")
 
# Configurer le micro
recognizer = KaldiRecognizer(model, 16000)
p = pyaudio.PyAudio()
stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000,
                input=True, frames_per_buffer=8000)
stream.start_stream()

print("🎤 Parlez dans le micro... (Ctrl+C pour arrêter)")

try:
    while True:
        data = stream.read(4000, exception_on_overflow=False)
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            print("🗣️ Vous avez dit :", result.get("text", ""))
except KeyboardInterrupt:
    print("\n⏹️ Arrêté par l'utilisateur")
finally:
    stream.stop_stream()
    stream.close()
    p.terminate()