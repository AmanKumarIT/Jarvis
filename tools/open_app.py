import os
import shutil

KNOWN_APPS = {
    "chrome": r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "vscode": r"C:\Users\DELL\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "notepad": "notepad.exe"
}

def open_app(app_name):
    app_name = app_name.lower()

    try:
        # 1. Try known apps
        if app_name in KNOWN_APPS:
            os.startfile(KNOWN_APPS[app_name])
            return f"Opening {app_name}"

        # 2. Try system PATH
        executable = shutil.which(app_name)
        if executable:
            os.startfile(executable)
            return f"Opening {app_name}"

        return f"{app_name} not found"

    except Exception as e:
        print("OPEN_APP ERROR:", e)
        return f"Failed to open {app_name}"
