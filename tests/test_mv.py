# import unittest
import unittest
from unittest.mock import patch, MagicMock
from src.core.mv_command import mv


class TestMv(unittest.TestCase):

    @patch("logging.Logger.error")
    def test_missing_arguments(self, mock_err):
        mv(".", "dest")
        mock_err.assert_called_once()
        self.assertIn("Please specify both source", mock_err.call_args[0][0])

        mock_err.reset_mock()
        mv("src", "")
        mock_err.assert_called_once()
        self.assertIn("Please specify both source", mock_err.call_args[0][0])

    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("src.core.mv_command.shutil.move")
    @patch("src.core.mv_command.Path.is_dir", return_value=False)
    @patch("src.core.mv_command.Path.exists", side_effect=[False, False])
    def test_move_file(self, mock_exists, mock_isdir, mock_move, mock_print, mock_info):
        mv("file.txt", "newfile.txt")

        mock_move.assert_called_once_with("file.txt", "newfile.txt")
        mock_print.assert_called_once()
        self.assertIn("Moved file 'file.txt' to 'newfile.txt'",
                      mock_print.call_args[0][0])

    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("src.core.mv_command.shutil.move")
    @patch("src.core.mv_command.Path.is_dir", side_effect=[True, False])
    @patch("src.core.mv_command.Path.exists", side_effect=[False, False])
    def test_move_directory(self, mock_exists, mock_isdir, mock_move, mock_print, mock_info):
        mv("folder", "dest")

        mock_move.assert_called_once_with("folder", "dest")
        mock_print.assert_called_once()
        self.assertIn("Moved directory 'folder' to 'dest'",
                      mock_print.call_args[0][0])

    @patch("logging.Logger.error")
    @patch("src.core.mv_command.shutil.move")
    @patch("src.core.mv_command.Path.is_dir", return_value=False)
    @patch("src.core.mv_command.Path.exists", side_effect=[True, True])
    def test_dest_exists_file(self, mock_exists, mock_isdir, mock_move, mock_err):
        mv("a.txt", "b.txt")
        mock_err.assert_called_once()
        self.assertIn("already exists", mock_err.call_args[0][0])

    @patch("logging.Logger.error")
    @patch("src.core.mv_command.Path.is_dir", side_effect=[True, True])
    @patch("src.core.mv_command.Path.exists", side_effect=[True, True])
    def test_dest_exists_inside_directory(self, mock_exists, mock_isdir,  mock_err):
        mv("a.txt", "/folder")
        mock_err.assert_called_once()
        self.assertIn("already exists", mock_err.call_args[0][0])

    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("src.core.mv_command.shutil.move")
    @patch("src.core.mv_command.Path.is_dir", side_effect=[False, True])
    @patch("src.core.mv_command.Path.exists", side_effect=[True, False])
    def test_move_into_directory(self, mock_exists, mock_isdir, mock_move, mock_print, mock_info):
        mv("a.txt", "/folder")

        args, _ = mock_move.call_args
        src, dst = args

        self.assertEqual(src, "a.txt")
        self.assertTrue(dst.endswith("a.txt"))

        mock_print.assert_called_once()
        self.assertIn("Moved file 'a.txt' to", mock_print.call_args[0][0])

    @patch("logging.Logger.error")
    @patch("src.core.mv_command.shutil.move", side_effect=PermissionError("no access"))
    @patch("src.core.mv_command.Path.is_dir", return_value=False)
    @patch("src.core.mv_command.Path.exists", side_effect=[False, False])
    def test_permission_error(self, mock_exists, mock_isdir, mock_move, mock_err):
        mv("file.txt", "dest.txt")

        mock_err.assert_called_once()
        self.assertIn("Permission denied", mock_err.call_args[0][0])


if __name__ == "__main__":
    unittest.main()
