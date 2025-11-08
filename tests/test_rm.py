from pathlib import Path
import unittest
from unittest.mock import patch, MagicMock
from src.core.rm_command import rm, confirm_action, is_protected_directory


class TestRM(unittest.TestCase):

    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("os.remove")
    @patch("src.core.rm_command.Path.is_file", return_value=True)
    def test_remove_file(self, mock_isfile, mock_remove, mock_print, mock_info):
        rm("", "file.txt")

        mock_remove.assert_called_once()
        mock_print.assert_called_once()
        self.assertIn("deleted", mock_print.call_args[0][0])

    @patch("logging.Logger.error")
    @patch("src.core.rm_command.is_protected_directory", return_value=False)
    @patch("src.core.rm_command.Path.is_file", return_value=False)
    @patch("src.core.rm_command.Path.is_dir", return_value=True)
    def test_remove_directory_without_r(self, mock_isdir, mock_isfile, mock_prot, mock_err):
        rm("", "folder")

        mock_err.assert_called_once()
        self.assertIn("Use -r flag", mock_err.call_args[0][0])

    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("src.core.rm_command.is_protected_directory", return_value=True)
    @patch("src.core.rm_command.Path.is_file", return_value=False)
    @patch("src.core.rm_command.Path.is_dir", return_value=True)
    def test_protected_directory(self, mock_isdir, mock_isfile, mock_prot, mock_print, mock_info):
        rm("", "/")

        mock_print.assert_called_once_with("Operation cancelled")
        mock_info.assert_any_call("Operation cancelled")


    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("shutil.rmtree")
    @patch("src.core.rm_command.confirm_action", return_value=True)
    @patch("src.core.rm_command.is_protected_directory", return_value=False)
    @patch("src.core.rm_command.Path.is_file", return_value=False)
    @patch("src.core.rm_command.Path.is_dir", return_value=True)
    def test_rm_recursive_confirmed(self, mock_isdir, mock_isfile, mock_prot, mock_confirm, mock_rmtree, mock_print, mock_info):
        rm("-r", "folder")

        mock_confirm.assert_called_once()
        mock_rmtree.assert_called_once()
        mock_print.assert_called_once()
        self.assertIn("deleted", mock_print.call_args[0][0])

    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("src.core.rm_command.confirm_action", return_value=False)
    @patch("src.core.rm_command.is_protected_directory", return_value=False)
    @patch("src.core.rm_command.Path.is_file", return_value=False)
    @patch("src.core.rm_command.Path.is_dir", return_value=True)
    def test_rm_recursive_cancelled(self, mock_isdir, mock_isfile, mock_prot, mock_confirm, mock_print, mock_info):
        rm("-r", "folder")

        mock_confirm.assert_called_once()
        mock_print.assert_called_once_with("Operation cancelled")
        mock_info.assert_any_call("Operation cancelled")


    @patch("builtins.input", return_value="y")
    @patch("logging.Logger.info")
    def test_confirm_yes(self, mock_info, mock_input):
        self.assertTrue(confirm_action("Delete?"))

    @patch("builtins.input", return_value="n")
    @patch("logging.Logger.info")
    def test_confirm_no(self, mock_info, mock_input):
        self.assertFalse(confirm_action("Delete?"))


    @patch("src.core.rm_command.Path.resolve", return_value=Path("/"))
    def test_is_protected_root(self, mock_res):
        self.assertTrue(is_protected_directory(Path("/")))

    @patch("src.core.rm_command.Path.resolve")
    @patch("src.core.rm_command.Path.home", return_value=Path("/home/user"))
    def test_is_protected_home(self, mock_home, mock_resolve):
        mock_resolve.return_value = Path("/home/user")
        self.assertTrue(is_protected_directory(Path("/home/user")))

    @patch("src.core.rm_command.Path.resolve", return_value=Path("/tmp"))
    @patch("src.core.rm_command.Path.home", return_value=Path("/home/user"))
    def test_not_protected(self, mock_home, mock_resolve):
        self.assertFalse(is_protected_directory(Path("/tmp")))


if __name__ == "__main__":
    unittest.main()
