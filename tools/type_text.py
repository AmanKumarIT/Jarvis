import pyautogui
import pygetwindow as gw
import time
import os


def is_notepad_open():
    windows = gw.getWindowsWithTitle("Notepad")
    return len(windows) > 0


def focus_notepad():
    windows = gw.getWindowsWithTitle("Notepad")
    if windows:
        windows[0].activate()
        time.sleep(0.5)


def open_and_type(text, append=False):
    try:
        # 1️⃣ If not open → open
        if not is_notepad_open():
            os.startfile("notepad.exe")
            time.sleep(1.5)

        else:
            focus_notepad()
            # pyautogui.hotkey("ctrl","N")
            time.sleep(0.2)

        # 3️⃣ Write text
        # Move cursor to end before writing
        pyautogui.hotkey("ctrl", "end")
        time.sleep(0.2)

        pyautogui.write(text, interval=0.05)
        pyautogui.write(" ")

        return "Done"

    except Exception as e:
        print("TYPE ERROR:", e)
        return "Failed to type"
