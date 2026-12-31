
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException
from logger_config import get_logger
from config import CONNECTION_TIMEOUT, FAST_CLI

logger = get_logger(__name__)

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
