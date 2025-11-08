import unittest
from unittest.mock import patch, MagicMock
from src.core.ls_command import ls


class TestLs(unittest.TestCase):

    @patch("builtins.print")
    @patch("os.listdir", return_value=["a.txt", "b.txt"])
    @patch("logging.Logger.info")
    def test_ls_basic(self, mock_info, mock_listdir, mock_print):
        ls("", "/test")

        mock_listdir.assert_called_once_with("/test")
        mock_print.assert_any_call("a.txt")
        mock_print.assert_any_call("b.txt")
        self.assertEqual(mock_print.call_count, 2)
        mock_info.assert_called_with("Listing: /test")

    @patch("builtins.print")
    @patch("os.listdir", return_value=[])
    @patch("logging.Logger.info")
    def test_ls_basic_empty(self, mock_info, mock_listdir, mock_print):
        ls("", "/empty")

        mock_listdir.assert_called_once_with("/empty")
        mock_print.assert_not_called()
        mock_info.assert_called_with("Listing: /empty")

    @patch("builtins.print")
    @patch("logging.Logger.info")
    @patch("pathlib.Path.iterdir")
    def test_ls_long(self, mock_iterdir, mock_info, mock_print):

        m1 = MagicMock()
        m2 = MagicMock()

        m1.name = "file1.txt"
        m2.name = "file2.txt"


        m1.stat.return_value.st_mode = 0o100644
        m1.stat.return_value.st_size = 123
        m1.stat.return_value.st_mtime = 1700000000 

        m2.stat.return_value.st_mode = 0o000
        m2.stat.return_value.st_size = 124
        m2.stat.return_value.st_mtime = 1700000500

        mock_iterdir.return_value = [m1, m2]

        ls("-l", "/test")

        mock_iterdir.assert_called_once()

        self.assertEqual(mock_print.call_count, 2)

        mock_info.assert_called_with("Listing (long): /test")

    @patch("logging.Logger.error")
    @patch("os.listdir", side_effect=FileNotFoundError)
    def test_ls_basic_not_found(self, mock_listdir, mock_err):
        ls("", "/missing")
        mock_err.assert_called_once()
        self.assertIn("not found", mock_err.call_args[0][0])

    @patch("logging.Logger.error")
    @patch("os.listdir", side_effect=PermissionError)
    def test_ls_basic_permission(self, mock_listdir, mock_err):
        ls("", "/secure")
        mock_err.assert_called_once()
        self.assertIn("No permission", mock_err.call_args[0][0])

    @patch("logging.Logger.error")
    @patch("pathlib.Path.iterdir", side_effect=PermissionError)
    def test_ls_long_permission(self, mock_iterdir, mock_err):
        ls("-l", "/secure")
        mock_err.assert_called_once()
        self.assertIn("No permission", mock_err.call_args[0][0])


if __name__ == "__main__":
    unittest.main()

