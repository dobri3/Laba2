import unittest
from unittest.mock import patch, MagicMock
from src.core.cat_command import cat, validation_cat


class TestCat(unittest.TestCase):

    @patch("logging.Logger.error")
    @patch("src.core.cat_command.Path.is_file", return_value=False)
    def test_validation_not_file(self, mock_isfile, mock_err):
        result = validation_cat("folder/")
        self.assertIsNone(result)
        mock_err.assert_called_once()
        self.assertIn("directory, not a file", mock_err.call_args[0][0])

    @patch("src.core.cat_command.Path.is_file", return_value=True)
    def test_validation_ok(self, mock_isfile):
        result = validation_cat("file.txt")
        self.assertEqual(result, 1)

    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("src.core.cat_command.Path.read_text", return_value="Hello world")
    @patch("src.core.cat_command.Path.is_file", return_value=True)
    def test_cat_prints_content(self, mock_isfile, mock_read, mock_print, mock_info):
        cat("file.txt")

        mock_read.assert_called_once()
        mock_print.assert_called_once_with("Hello world")
        mock_info.assert_any_call("Reading file file.txt")

    @patch("logging.Logger.error")
    @patch("src.core.cat_command.Path.read_text", side_effect=IOError("disk error"))
    @patch("src.core.cat_command.Path.is_file", return_value=True)
    def test_cat_io_error(self, mock_isfile, mock_read, mock_err):
        cat("badfile.txt")

        mock_err.assert_called_once()
        self.assertIn("Input/output error", mock_err.call_args[0][0])
        self.assertIn("badfile.txt", mock_err.call_args[0][0])


if __name__ == "__main__":
    unittest.main()
