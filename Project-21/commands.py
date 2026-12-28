def get_device_info(connection, command):
    try:
        output = connection.send_command(command)
        return output

    except Exception as error:
        print(f"Command execution failed: {error}")
        return None