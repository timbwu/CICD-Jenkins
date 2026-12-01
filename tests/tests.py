import unittest
from unittest.mock import patch
import app


class TestApp(unittest.TestCase):

    @patch("builtins.print")
    def test_main(self, mock_print):
        app.main()
        mock_print.assert_called_once_with("Hello, Jenkins!")


if __name__ == "__main__":
    unittest.main()
