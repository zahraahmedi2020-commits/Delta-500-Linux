
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException
from logger_config import get_logger
from config import (
    DEVICE_TYPE,
    CONNECTION_TIMEOUT,
    FAST_CLI,
    SSH_HOST,
    SSH_USERNAME,
    SSH_PASSWORD,
)

logger = get_logger(__name__)
def connect_linux():
    connection_params = {
        "device_type": "linux",
        "host": SSH_HOST,
        "username": SSH_USERNAME,
        "password": SSH_PASSWORD,
        "timeout": CONNECTION_TIMEOUT,
        "fast_cli": FAST_CLI,
    }
    try:
        connection = ConnectHandler(**connection_params)
        logger.info("SSH Connection successful: %s", SSH_HOST)
        print(f"SSH Connection successful: {SSH_HOST}")
        return connection
    except NetmikoTimeoutException:
        logger.warning(
            "SSH Connection timed out  %s", SSH_HOST)
        print(f"SSH Connection timed out")

    except NetmikoAuthenticationException:
        logger.error(
            "SSH Authentication failed : %s", SSH_HOST)
        print(f"SSH Authentication failed")

    except Exception:
        logger.exception(
            "Unexpected SSH connection error  %s", SSH_HOST)
        print(f"Unexpected SSH connection error")

    return None



def connect_device(device):
    connection_params = {
        "device_type": device.device_type,
        "host": device.ip,
        "username": device.username,
        "password": device.password,
        "timeout": CONNECTION_TIMEOUT,
        "fast_cli": FAST_CLI,
    }

    try:
        connection = ConnectHandler(**connection_params)
        logger.info("Connected to device: %s", device.name)
        print(f"Connected to {device.name}")
        return connection

    except NetmikoTimeoutException:
        logger.warning(
            "Connection timed out for device %s at %s",
            device.name,
            device.ip,
        )
        print(f"Connection timed out: {device.ip}")

    except NetmikoAuthenticationException:
        logger.error(
            "Authentication failed for device %s at %s",
            device.name,
            device.ip,
        )
        print(f"Authentication failed: {device.name}")

    except Exception:
        logger.exception(
            "Unexpected error while connecting to device %s at %s",
            device.name,
            device.ip,
        )
        print(f"Unexpected connection error: {device.name}")

    return None
