import unittest
from unittest.mock import patch, MagicMock
from src.core.zip_command import (
    validation_zip_cmd,
    validation_unzip,
    zip_cmd,
    unzip
)


class TestZipValidation(unittest.TestCase):

    @patch("logging.Logger.error")
    def test_zip_empty_archive_name(self, mock_err):
        validation_zip_cmd("folder", "")
        mock_err.assert_called_once()

    @patch("logging.Logger.error")
    @patch("src.core.zip_command.Path.is_dir", return_value=False)
    def test_zip_not_directory(self, mock_isdir, mock_err):
        validation_zip_cmd("not_dir", "arch.zip")
        mock_err.assert_called_once()

    @patch("logging.Logger.error")
    @patch("src.core.zip_command.Path.exists", return_value=True)
    @patch("src.core.zip_command.Path.is_dir", return_value=True)
    def test_zip_archive_exists(self, mock_isdir, mock_exists, mock_err):
        validation_zip_cmd("folder", "arch.zip")
        mock_err.assert_called_once()

    @patch("logging.Logger.error")
    @patch("os.access", return_value=False)
    @patch("src.core.zip_command.Path.exists", return_value=False)
    @patch("src.core.zip_command.Path.is_dir", return_value=True)
    def test_zip_no_write_permission(self, mock_isdir, mock_exists, mock_access, mock_err):
        validation_zip_cmd("folder", "arch.zip")
        mock_err.assert_called_once()

    @patch("os.access", return_value=True)
    @patch("src.core.zip_command.Path.exists", return_value=False)
    @patch("src.core.zip_command.Path.is_dir", return_value=True)
    def test_zip_validation_ok(self, mock_isdir, mock_exists, mock_access):
        result = validation_zip_cmd("folder", "arch.zip")
        self.assertTrue(result)


class TestUnzipValidation(unittest.TestCase):

    @patch("logging.Logger.error")
    @patch("src.core.zip_command.Path.is_dir", return_value=False)
    def test_unzip_not_zip(self, mock_isdir, mock_err):
        validation_unzip("file.txt")
        mock_err.assert_called_once()

    @patch("logging.Logger.error")
    @patch("os.access", return_value=False)
    def test_unzip_no_write_permission(self, mock_access, mock_err):
        validation_unzip("file.zip")
        mock_err.assert_called_once()

    @patch("os.access", return_value=True)
    def test_unzip_ok(self, mock_access):
        self.assertTrue(validation_unzip("file.zip"))


class TestZipCommand(unittest.TestCase):

    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("zipfile.ZipFile")
    @patch("os.walk", return_value=[("folder", [], ["a.txt", "b.txt"])])
    @patch("src.core.zip_command.validation_zip_cmd", return_value=True)
    def test_zip_success(self, mock_val, mock_walk, mock_zip, mock_print, mock_info):
        zip_cmd("folder", "arch.zip")

        mock_zip.assert_called_once()
        mock_print.assert_called_once()
        self.assertIn("Created archive", mock_print.call_args[0][0])


class TestUnzipCommand(unittest.TestCase):

    @patch("src.core.zip_command.validation_unzip", return_value=None)
    @patch("builtins.print")
    @patch("logging.Logger.info")
    def test_unzip_validation_failed(self, mock_info, mock_print, mock_val):
        unzip("arch.zip")

        for msg in [c.args[0] for c in mock_info.call_args_list]:
            self.assertNotIn("Extracted", msg)

        mock_print.assert_not_called()

    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("zipfile.ZipFile")
    @patch("src.core.zip_command.validation_unzip", return_value=True)
    def test_unzip_success(self, mock_val, mock_zip, mock_print, mock_info):
        unzip("arch.zip")

        mock_zip.assert_called_once()
        mock_print.assert_called_once()
        self.assertIn("Extracted", mock_print.call_args[0][0])


if __name__ == "__main__":
    unittest.main()
