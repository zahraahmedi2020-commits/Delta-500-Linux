
from linux_commands import get_linux_info
from cisco_commands import get_cisco_info

def get_device_info(connection, command):
    try:
        output = connection.send_command(command)
        return output

    except Exception as error:
        print(f"Command execution failed: {error}")
        return None


def execute_device_command(connection, device_type, command):

    if device_type == "linux":
        return get_linux_info(connection, command)

    elif device_type == "cisco_ios":
        return get_cisco_info(connection, command)

    else:
        print(f"Unsupported device type: {device_type}")
        return None
