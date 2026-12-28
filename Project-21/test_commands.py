import unittest
from unittest.mock import Mock
from commands import get_device_info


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


if __name__ == "__main__":
    unittest.main()