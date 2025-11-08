import unittest
from unittest.mock import patch, MagicMock
from src.core.tar_command import (
    validation_tar,
    validation_untar,
    tar,
    untar,
)
from pathlib import Path
import tarfile


class TestTarValidation(unittest.TestCase):

    @patch("logging.Logger.error")
    @patch("src.core.tar_command.Path.is_dir", return_value=False)
    def test_validation_tar_not_directory(self, mock_isdir, mock_err):
        validation_tar("notdir", "arch.tgz")
        mock_err.assert_called_once()

    @patch("logging.Logger.error")
    @patch("src.core.tar_command.Path.exists", return_value=True)
    @patch("src.core.tar_command.Path.is_dir", return_value=True)
    def test_validation_tar_archive_exists(self, mock_isdir, mock_exists, mock_err):
        validation_tar("folder", "arch.tgz")
        mock_err.assert_called_once()

    @patch("logging.Logger.error")
    @patch("src.core.tar_command.Path.exists", return_value=False)
    @patch("src.core.tar_command.Path.is_dir", return_value=True)
    def test_validation_tar_wrong_extension(self, mock_isdir, mock_exists, mock_err):
        validation_tar("folder", "archive.txt")
        mock_err.assert_called_once()

    @patch("src.core.tar_command.Path.exists", return_value=False)
    @patch("src.core.tar_command.Path.is_dir", return_value=True)
    def test_validation_tar_ok(self, mock_isdir, mock_exists):
        self.assertTrue(validation_tar("folder", "arch.tgz"))


class TestUntarValidation(unittest.TestCase):

    @patch("logging.Logger.error")
    def test_validation_untar_wrong_extension(self, mock_err):
        validation_untar("file.zip")
        mock_err.assert_called_once()

    def test_validation_untar_ok(self):
        self.assertTrue(validation_untar("file.tgz"))


class TestTarCommand(unittest.TestCase):

    @patch("src.core.tar_command.validation_tar", return_value=None)
    @patch("logging.Logger.info")
    @patch("builtins.print")
    def test_tar_validation_failed(self, mock_print, mock_info, mock_val):
        tar("folder", "arch.tgz")

        for msg in [c.args[0] for c in mock_info.call_args_list]:
            self.assertNotIn("Created archive", msg)

        mock_print.assert_not_called()

    @patch("tarfile.open")
    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("src.core.tar_command.validation_tar", return_value=True)
    def test_tar_success(self, mock_val, mock_print, mock_info, mock_taropen):
        mock_tar = MagicMock()
        mock_taropen.return_value.__enter__.return_value = mock_tar

        tar("folder", "arch.tgz")

        mock_tar.add.assert_called_once()
        mock_print.assert_called_once()
        self.assertIn("Created archive", mock_print.call_args[0][0])


class TestUntarCommand(unittest.TestCase):

    @patch("src.core.tar_command.validation_untar", return_value=None)
    @patch("logging.Logger.info")
    @patch("builtins.print")
    def test_untar_validation_failed(self, mock_print, mock_info, mock_val):
        untar("archive.tgz")

        for msg in [c.args[0] for c in mock_info.call_args_list]:
            self.assertNotIn("Extracted", msg)

        mock_print.assert_not_called()

    @patch("tarfile.open")
    @patch("logging.Logger.info")
    @patch("builtins.print")
    @patch("src.core.tar_command.validation_untar", return_value=True)
    def test_untar_success(self, mock_val, mock_print, mock_info, mock_taropen):
        mock_tar = MagicMock()
        mock_taropen.return_value.__enter__.return_value = mock_tar

        untar("archive.tgz")

        mock_tar.extractall.assert_called_once()
        mock_print.assert_called_once()
        self.assertIn("Extracted", mock_print.call_args[0][0])

    @patch("logging.Logger.error")
    @patch("tarfile.open", side_effect=tarfile.ReadError)
    @patch("src.core.tar_command.validation_untar", return_value=True)
    def test_untar_invalid_archive(self, mock_val, mock_open, mock_err):
        untar("bad.tgz")

        mock_err.assert_called_once()
        self.assertIn("not a valid tgz", mock_err.call_args[0][0])


if __name__ == "__main__":
    unittest.main()
