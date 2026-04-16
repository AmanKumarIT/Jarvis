import pyttsx3
import threading

engine = pyttsx3.init()
engine.setProperty("rate", 180)

tts_lock = threading.Lock()

def speak(text):
    def run():
        with tts_lock:
            engine.say(text)
            engine.runAndWait()

    threading.Thread(target=run, daemon=True).start()