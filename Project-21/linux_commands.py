
def get_linux_info(connection, command):
    try:
        output = connection.send_command(command)
        return output

    except Exception as error:
        print(f"Linux command execution failed: {error}")
        return None
