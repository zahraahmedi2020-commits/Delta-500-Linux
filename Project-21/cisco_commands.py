
def get_cisco_info(connection, command):
    try:
        output = connection.send_command(command)
        return output

    except Exception as error:
        print(f"Cisco command execution failed: {error}")
        return None
