import unittest
from unittest.mock import patch, MagicMock
from src.core.cp_command import cp 


class TestCp(unittest.TestCase):

    @patch("logging.Logger.error")
    def test_missing_destination(self, mock_err):
        cp("", "source.txt", "")
        mock_err.assert_called_once()
        self.assertIn("missing destination", mock_err.call_args[0][0])

    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("shutil.copy2")
    @patch("src.core.cp_command.Path.is_file", return_value=True)
    @patch("src.core.cp_command.Path.is_dir", return_value=False)
    def test_copy_file(self, mock_isdir, mock_isfile, mock_copy2, mock_print, mock_info):
        cp("", "a.txt", "b.txt")

        mock_copy2.assert_called_once()
        mock_print.assert_called_once_with("Copied 'a.txt' to 'b.txt'")


    @patch("logging.Logger.error")
    @patch("src.core.cp_command.Path.is_file", return_value=False)
    @patch("src.core.cp_command.Path.is_dir", return_value=True)
    def test_directory_no_recursive_flag(self, mock_isdir, mock_isfile, mock_err):
        cp("", "/dir", "/dest")
        mock_err.assert_called_once()
        self.assertIn("Use -r for recursive copy", mock_err.call_args[0][0])

    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("shutil.copytree")
    @patch("src.core.cp_command.Path.is_file", return_value=False)
    @patch("src.core.cp_command.Path.is_dir", side_effect=[True, True])
    def test_directory_recursive(self, mock_isdir, mock_isfile, mock_copytree, mock_print, mock_info):
        cp("-r", "/dir", "/dest")

        mock_copytree.assert_called_once()
        mock_print.assert_called_once()
        self.assertIn("Copied directory '/dir' to", mock_print.call_args[0][0])

    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("shutil.copytree")
    @patch("src.core.cp_command.Path.is_file", return_value=False)
    @patch("src.core.cp_command.Path.is_dir", side_effect=[True, True])
    def test_dir_recursive_destination_is_dir(self, mock_isdir, mock_isfile, mock_copytree, mock_print, mock_info):
        cp("-r", "/source", "/dest")

        args, kwargs = mock_copytree.call_args
        final_dest = args[1]

        self.assertTrue(str(final_dest).endswith("source"))

    @patch("logging.Logger.error")
    @patch("shutil.copytree", side_effect=FileExistsError)
    @patch("src.core.cp_command.Path.is_file", return_value=False)
    @patch("src.core.cp_command.Path.is_dir", side_effect=[True, False])
    def test_copytree_exists_error(self, mock_isdir, mock_isfile, mock_copytree, mock_err):
        cp("-r", "/dir", "/dest")

        mock_err.assert_called_once()
        self.assertIn("already exists", mock_err.call_args[0][0])


if __name__ == "__main__":
    unittest.main()
