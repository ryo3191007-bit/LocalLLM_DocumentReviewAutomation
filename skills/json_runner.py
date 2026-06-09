import json
from file_ops import (
    create_file,
    read_file,
    update_file,
    delete_file,
    list_files
)


def run_command(command_json):
    try:
        cmd = json.loads(command_json)
        action = cmd.get("action")

        if action == "create_file":
            result = create_file(cmd["path"], cmd["content"])

        elif action == "read_file":
            result = read_file(cmd["path"])

        elif action == "update_file":
            result = update_file(cmd["path"], cmd["content"])

        elif action == "delete_file":
            result = delete_file(cmd["path"])

        elif action == "list_files":
            result = list_files(cmd.get("path", ""))

        else:
            return {
                "status": "error",
                "message": f"unknown action: {action}"
            }

        return {
            "status": "success",
            "action": action,
            "result": result
        }

    except json.JSONDecodeError:
        return {
            "status": "error",
            "message": "invalid json"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }