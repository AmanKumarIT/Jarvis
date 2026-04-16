import pyautogui

import pygetwindow as gw
import time


def focus_browser():
    browsers = ["chrome", "edge", "firefox", "brave"]

    windows = gw.getAllTitles()

    for title in windows:
        for browser in browsers:
            if browser in title.lower():
                win = gw.getWindowsWithTitle(title)[0]
                if win.isMinimized:
                    win.restore()
                win.activate()
                time.sleep(0.5)
                return True

    return False


def pause_video():
    pyautogui.press("k")
    return "Paused"


def play_video():
    pyautogui.press("k")
    return "Playing"


def forward_video():
    pyautogui.press("l")
    return "Skipping forward"


def backward_video():
    pyautogui.press("j")
    return "Skipping backward"


def next_video():
    pyautogui.hotkey("shift", "n")
    return "Next video"


def previous_video():
    pyautogui.hotkey("shift", "p")
    return "Previous video"