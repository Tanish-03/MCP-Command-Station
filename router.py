from datetime import datetime

def handle_command(command: str):
    """
    Basic MCP router:
    - Interprets user command
    - Routes it to a simulated 'tool'
    - Returns a JSON-like dictionary as MCP would
    """
    command = command.lower().strip()

    if command == "status":
        return {
            "tool": "system_status",
            "result": " MCP Node is active",
            "timestamp": datetime.now().isoformat()
        }

    elif command == "time":
        return {
            "tool": "clock",
            "result": f"Current time: {datetime.now().strftime('%H:%M:%S')}"
        }

    elif command == "help":
        return {
            "tool": "help_menu",
            "result": "Available commands: status, time, help"
        }

    else:
        return {
            "tool": "unknown",
            "result": f" Command '{command}' not recognized. Try 'help'."
        }
