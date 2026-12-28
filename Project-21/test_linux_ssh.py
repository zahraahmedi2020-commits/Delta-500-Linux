from netmiko import ConnectHandler
from config import SSH_HOST , SSH_USERNAME, SSH_PASSWORD, CONNECTION_TIMEOUT
def run_linux_ssh_test():
    device = {
        "device_type":"linux",
        "host": SSH_HOST,  
        "username": SSH_USERNAME,
        "password": SSH_PASSWORD,
        "port": 22,
        "timeout" : CONNECTION_TIMEOUT,
    }
    connection = ConnectHandler(**device)
    print("SSH Connection Successful!")
    output = connection.send_command("hostname")
    print("Remote Hostname:", output)
    commands = [
       "hostname",
       "whoami",
       "uptime",
       "free -h",
       "df -h",
       "id",
       "sudo -n -l",
     ]
    results = {}
    for command in commands:
       output = connection.send_command(command)
       results[command] = output
    for command, output in results.items():
       print(f"\n Command: {command}")
       print(output)
    connection.disconnect()

if __name__ == "__main__":
    run_linux_ssh_test()