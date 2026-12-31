from device import Device
from connection import connect_device
from config import (
    SSH_HOST,
    SSH_USERNAME,
    SSH_PASSWORD,
)


def run_linux_ssh_test():

    linux_device = Device(
        name="Linux_VM",
        ip=SSH_HOST,
        device_type="linux",
        username=SSH_USERNAME,
        password=SSH_PASSWORD,
    )

    connection = connect_device(linux_device)

    if connection is None:
        print("Linux SSH connection failed.")
        return

    try:
        commands = [
            "hostname",
            "whoami",
            "uptime",
            "free -h",
            "df -h",
            "id",
            "sudo -n -l",
        ]

        for command in commands:
            output = connection.send_command(command)
            print(f"\nCommand: {command}")
            print(output)

    finally:
        connection.disconnect()
        print("\nSSH connection closed.")


if __name__ == "__main__":
    run_linux_ssh_test()
