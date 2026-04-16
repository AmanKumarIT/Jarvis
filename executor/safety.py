# executor/safety.py

ALLOWED_TOOLS = [
    "open_app",
    "browser_search",
    "system_control",
    "file_operation",
    "volume_control"
]

DANGEROUS_ACTIONS = [
    "delete_file",
    "shutdown",
    "restart"
]


def validate_command(command):

    if not isinstance(command, dict):
        return False, "Invalid command format"

    tool = command.get("tool")

    if tool not in ALLOWED_TOOLS:
        return False, "Tool not allowed"

    return True, "Valid"


def requires_confirmation(command):
    tool = command.get("tool")
    if tool in DANGEROUS_ACTIONS:
        return True
    return False