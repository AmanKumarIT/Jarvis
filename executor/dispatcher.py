from tools.open_app import open_app
from tools.browser import browser_search
from tools.type_text import open_and_type


def dispatch(command):

    if not command:
        return "I couldn't understand that."

    if not isinstance(command, dict):
        print("Invalid command structure:", command)
        return "Invalid command format."

    tool = command.get("tool")
    params = command.get("parameters", {})

    if not tool:
        print("Missing tool key:", command)
        return "Invalid command."

    if tool == "open_app":
        return open_app(params.get("app_name"))

    elif tool == "browser_search":
        return browser_search(params.get("query"))

    elif tool == "open_and_type":
        return open_and_type(
            params.get("app_name"),
            params.get("text")
        )

    elif tool == "chat":
        return params.get("response", "Okay.")

    return "Unknown command."
