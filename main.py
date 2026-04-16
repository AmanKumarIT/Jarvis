from audio.speech_to_text import start_background_listener
from audio.text_to_speech import speak
from brain.llm import get_intent
from executor.dispatcher import dispatch
import speech_recognition as sr
import threading
import time
import queue

buffer_text = ""
listening_active = False
last_speech_time = 0
SILENCE_THRESHOLD = 3

notes_mode = False
notes_buffer = ""

WAKE_WORD = "jarvis"
command_queue = queue.Queue()


def process_commands():
    while True:
        command_text = command_queue.get()

        try:
            print("Processing:", command_text)
            text = command_text.lower()

            # 1️⃣ Open notepad and write
            # WRITE TO NOTEPAD
            if "write" in text or "append" in text:
            
                from tools.type_text import open_and_type

                append_mode = "append" in text

                # Extract text after write/append
                if "write" in text:
                    _, content = text.split("write", 1)
                elif "append" in text:
                    _, content = text.split("append", 1)

                result = open_and_type(content.strip(), append=append_mode)

                speak(result)
                continue
            
            
            # 2️⃣ Open app (simple case)
            if text.startswith("open "):
                from tools.open_app import open_app
                app = text.replace("open ", "").strip()
                result = open_app(app)
                speak(result)
                continue

            # 3️⃣ Play music
            if text.startswith("play "):
                from tools.music_player import play_song

                song = text.replace("play ", "").strip()
                result = play_song(song)
                speak(result)
                continue

            # 4️⃣ Volume control
            if "volume" in text:
            
                from tools.volume_control import set_volume, change_volume

                # Set specific percentage
                import re
                match = re.search(r'(\d+)', text)

                if "set" in text and match:
                    percent = int(match.group(1))
                    result = set_volume(percent)
                    speak(result)
                    continue
                
                # Increase
                if "increase" in text or "up" in text:
                    result = change_volume(0.1)
                    speak(result)
                    continue
                
                # Decrease
                if "decrease" in text or "down" in text:
                    result = change_volume(-0.1)
                    speak(result)
                    continue
                

            # 📝 Start Notes Mode
            if text == "take notes" or "take notes" in text:
                notes_mode = True
                notes_buffer = ""
                speak("Notes mode activated. Start speaking.")
                continue


            # VIDEO CONTROLS

            if "pause" in text:
                from tools.video_control import pause_video
                result = pause_video()
                speak(result)
                continue
            
            
            if "play" in text and "play " not in text:
                from tools.video_control import play_video
                result = play_video()
                speak(result)
                continue
            
            
            if "forward" in text or "skip forward" in text:
                from tools.video_control import forward_video
                result = forward_video()
                speak(result)
                continue
            
            
            if "back" in text or "rewind" in text:
                from tools.video_control import backward_video
                result = backward_video()
                speak(result)
                continue
            
            
            if "next video" in text:
                from tools.video_control import next_video
                result = next_video()
                speak(result)
                continue
            
            
            if "previous video" in text:
                from tools.video_control import previous_video
                result = previous_video()
                speak(result)
                continue
            
            
            # ---------- FALLBACK TO EXISTING SYSTEM ----------

            command = get_intent(command_text)
            print("LLM OUTPUT:", command)

            if not command:
                speak("I didn't understand.")
                continue
            
            result = dispatch(command)
            print("DISPATCH RESULT:", result)

            speak(result)

        except Exception as e:
            print("PROCESS ERROR:", e)

        finally:
            command_queue.task_done()


def flush_buffer():
    global buffer_text, listening_active

    if buffer_text.strip():
        command_queue.put(buffer_text.strip())
        print("Queue added:", buffer_text.strip())

    buffer_text = ""
    listening_active = False

def callback(recognizer, audio):
    global buffer_text, listening_active, last_speech_time

    try:
        text = recognizer.recognize_google(audio).lower()
        print("Heard:", text)

        current_time = time.time()

        # Activate listening only once when wake word appears
        if WAKE_WORD in text:
            listening_active = True
            buffer_text = ""  # reset buffer cleanly
            text = text.replace(WAKE_WORD, "").strip()

        if listening_active and text:
            buffer_text += " " + text
            last_speech_time = current_time

    except Exception as e:
        print("Recognition error:", e)


def silence_watcher():
    global buffer_text, listening_active, last_speech_time

    while True:
        if listening_active and buffer_text.strip():
            if time.time() - last_speech_time > 2.5:
                final_command = buffer_text.strip()
                print("Final buffered command:", final_command)

                command_queue.put(final_command)

                buffer_text = ""
                listening_active = False

        time.sleep(0.2)


def run_assistant():
    print("Jarvis is running in background...")

    threading.Thread(target=process_commands, daemon=True).start()
    threading.Thread(target=silence_watcher, daemon=True).start()

    start_background_listener(callback)

    while True:
        time.sleep(1)


if __name__ == "__main__":
    run_assistant()
