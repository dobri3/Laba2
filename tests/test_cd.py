import unittest
from unittest.mock import patch, MagicMock
from src.core.cd_command import cd          


class TestCd(unittest.TestCase):

    @patch("builtins.print")
    @patch("logging.Logger.info")
    @patch("src.core.cd_command.os.chdir")
    @patch("src.core.cd_command.os.path.expanduser", return_value="/home/user")
    @patch("src.core.cd_command.Path.cwd", return_value="C:/current")
    def test_cd_empty_go_home(self, mock_cwd, mock_expand, mock_chdir, mock_info, mock_print):
        cd("")

        mock_expand.assert_called_once_with("~")
        mock_chdir.assert_called_once_with("/home/user")
        mock_print.assert_any_call("Current dir: C:/current")
        mock_info.assert_any_call("cd ")

    @patch("builtins.print")
    @patch("logging.Logger.info")
    @patch("src.core.cd_command.os.chdir")
    @patch("src.core.cd_command.os.path.expanduser", return_value="/home/user")
    @patch("src.core.cd_command.Path.cwd", return_value="C:/current")
    def test_cd_tilde(self, mock_cwd, mock_expand, mock_chdir, mock_info, mock_print):
        cd("~")

        mock_expand.assert_called_once_with("~")
        mock_chdir.assert_called_once_with("/home/user")

    @patch("builtins.print")
    @patch("logging.Logger.info")
    @patch("src.core.cd_command.os.chdir")
    @patch("src.core.cd_command.Path.cwd", return_value="C:/current")
    def test_cd_normal_path(self, mock_cwd, mock_chdir, mock_info, mock_print):
        cd("/my/path")

        mock_chdir.assert_called_once_with("/my/path")

    @patch("logging.Logger.error")
    @patch("src.core.cd_command.os.chdir", side_effect=FileNotFoundError)
    @patch("src.core.cd_command.Path.cwd", return_value="C:/current")
    @patch("builtins.print")
    def test_cd_not_found(self, mock_print, mock_cwd, mock_chdir, mock_err):
        cd("/bad/path")

        mock_err.assert_called_once()
        self.assertIn("/bad/path", mock_err.call_args[0][0])


if __name__ == "__main__":
    unittest.main()
