import unittest
from unittest.mock import patch
from src.core.parser import parse_input


class TestParseInput(unittest.TestCase):

    @patch("src.core.parser.invariant_validation")
    def test_command_only(self, mock_inv):
        parse_input("ls")
        mock_inv.assert_called_once_with("ls", "", ".", "")

    @patch("src.core.parser.invariant_validation")
    def test_one_path(self, mock_inv):
        parse_input("cd /home")
        mock_inv.assert_called_once_with("cd", "", "/home", "")

    @patch("src.core.parser.invariant_validation")
    def test_two_paths(self, mock_inv):
        parse_input("cp file.txt folder/")
        mock_inv.assert_called_once_with("cp", "", "file.txt", "folder/")

    @patch("src.core.parser.invariant_validation")
    def test_flag_single(self, mock_inv):
        parse_input("ls -l /tmp")
        mock_inv.assert_called_once_with("ls", "-l", "/tmp", "")

    @patch("src.core.parser.invariant_validation")
    def test_flag_two_paths(self, mock_inv):
        parse_input("mv -r src/ dest/")
        mock_inv.assert_called_once_with("mv", "-r", "src/", "dest/")

    @patch("src.core.parser.invariant_validation")
    def test_extra_whitespace(self, mock_inv):
        parse_input("   ls     -l      /var   ")
        mock_inv.assert_called_once_with("ls", "-l", "/var", "")

    @patch("src.core.parser.invariant_validation")
    def test_flag_no_paths(self, mock_inv):
        parse_input("ls -l")
        mock_inv.assert_called_once_with("ls", "-l", ".", "")

    @patch("src.core.parser.invariant_validation")
    def test_only_flag(self, mock_inv):
        parse_input("rm -f")
        mock_inv.assert_called_once_with("rm", "-f", ".", "")

    @patch("src.core.parser.invariant_validation")
    def test_internal_spaces(self, mock_inv):
        parse_input("cp    a.txt      b.txt")
        mock_inv.assert_called_once_with("cp", "", "a.txt", "b.txt")

    @patch("src.core.parser.invariant_validation")
    def test_dot_paths(self, mock_inv):
        parse_input("ls ./folder")
        mock_inv.assert_called_once_with("ls", "", "./folder", "")

    def test_invalid_input(self):
        result = parse_input("")
        self.assertIsNone(result)

    @patch("src.core.parser.invariant_validation")
    def test_long_flag_kept_whole(self, mock_inv):
        parse_input("cp -recursive file dst")
        mock_inv.assert_called_once_with("cp", "-recursive", "file", "dst")


if __name__ == "__main__":
    unittest.main()
