import speech_recognition as sr

recognizer = sr.Recognizer()
microphone = sr.Microphone()

def start_background_listener(callback):
    with microphone as source:
        recognizer.adjust_for_ambient_noise(source)

    # This runs in a separate thread
    recognizer.listen_in_background(microphone, callback)
