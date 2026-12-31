
import unittest
from unittest.mock import Mock, patch

from commands import get_device_info, execute_device_command


class TestCommands(unittest.TestCase):

    def test_command_success(self):
        connection = Mock()
        connection.send_command.return_value = "Interface is up"

        result = get_device_info(
            connection,
            "show ip interface brief"
        )

        self.assertEqual(result, "Interface is up")

    def test_command_failure(self):
        connection = Mock()
        connection.send_command.side_effect = Exception("SSH error")

        result = get_device_info(connection, "show version")

        self.assertIsNone(result)

    @patch("commands.get_linux_info")
    def test_linux_command_dispatch(self, mock_linux):
        connection = Mock()
        mock_linux.return_value = "Linux hostname"

        result = execute_device_command(
            connection,
            "linux",
            "hostname"
        )

        self.assertEqual(result, "Linux hostname")
        mock_linux.assert_called_once_with(connection, "hostname")

    def test_unsupported_device(self):
        connection = Mock()

        result = execute_device_command(
            connection,
            "unknown_device",
            "test command"
        )

        self.assertIsNone(result)

    @patch("commands.get_cisco_info")
    def test_cisco_command_dispatch(self, mock_cisco):
        connection = Mock()
        mock_cisco.return_value = "Cisco interface information"

        result = execute_device_command(
            connection,
            "cisco_ios",
            "show ip interface brief"
        )

        self.assertEqual(result, "Cisco interface information")
        mock_cisco.assert_called_once_with(
            connection,
            "show ip interface brief"
        )

if __name__ == "__main__":
    unittest.main()
