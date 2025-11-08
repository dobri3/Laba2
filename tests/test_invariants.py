import unittest
from unittest.mock import patch, MagicMock
from src.core.invariants import invariant_validation


class TestInvariantValidation(unittest.TestCase):

    @patch("logging.Logger.error")
    def test_unknown_command(self, mock_err):
        invariant_validation("unknown", "", ".", "")
        mock_err.assert_called_once()
        self.assertIn("Unknown command", mock_err.call_args[0][0])

    @patch("logging.Logger.error")
    def test_unknown_flag(self, mock_err):
        invariant_validation("ls", "-xyz", ".", "")
        mock_err.assert_called_once()
        self.assertIn("Unknown flag", mock_err.call_args[0][0])

    @patch("logging.Logger.error")
    @patch("pathlib.Path.exists", return_value=False)
    def test_curpath_missing(self, mock_exists, mock_err):
        invariant_validation("ls", "", "/does/not/exist", "")
        mock_err.assert_called_once()
        self.assertIn("does not exist", mock_err.call_args[0][0])

    @patch("src.core.invariants.router")
    @patch("pathlib.Path.exists", return_value=False)
    @patch("os.access", return_value=True)
    def test_curpath_dot_allowed(self, mock_access, mock_exists, mock_router):
        invariant_validation("ls", "", ".", "")
        mock_router.assert_called_once_with("ls", "", ".", "")

    @patch("logging.Logger.error")
    @patch("pathlib.Path.exists", return_value=True)
    @patch("src.core.invariants.os.access", side_effect=[False])
    def test_no_read_permission(self, mock_access, mock_exists, mock_err):
        invariant_validation("ls", "", ".", "")
        mock_err.assert_called_once()
        self.assertIn("Read permission denied", mock_err.call_args[0][0])

    @patch("logging.Logger.error")
    @patch("pathlib.Path.exists", return_value=True)
    @patch("src.core.invariants.os.access", side_effect=[True, False])   
    def test_no_write_permission(self, mock_access, mock_exists, mock_err):
        invariant_validation("ls", "", ".", "")
        mock_err.assert_called_once()
        self.assertIn("write permission denied", mock_err.call_args[0][0])

    # @patch("logging.Logger.error")
    # @patch("pathlib.Path.exists", side_effect=[True, True])  
    # @patch("src.core.invariants.os.access", side_effect=[True, True, True, True, False]) 
    # def test_dest_no_read_permission(self, mock_access, mock_exists, mock_err):
    #     invariant_validation("cp", "", "src", "dst")
    #     mock_err.assert_called_once()
    #     self.assertIn("Read permission denied", mock_err.call_args[0][0])

    # @patch("logging.Logger.error")
    # @patch("pathlib.Path.exists", side_effect=[True, True])  
    # @patch("src.core.invariants.os.access", side_effect=[True, True, True, True, True, False]) 
    # def test_dest_no_write_permission(self, mock_access, mock_exists, mock_err):
    #     invariant_validation("cp", "", "src", "dst")
    #     mock_err.assert_called_once()
    #     self.assertIn("write permission denied", mock_err.call_args[0][0])

    @patch("src.core.invariants.router")
    @patch("pathlib.Path.exists", side_effect=[True, False]) 
    @patch("os.access", return_value=True)
    def test_router_called_dest_missing(self, mock_access, mock_exists, mock_router):
        invariant_validation("cp", "", "src", "dst")
        mock_router.assert_called_once_with("cp", "", "src", "dst")

    @patch("src.core.invariants.router")
    @patch("pathlib.Path.exists", side_effect=[True, True]) 
    @patch("os.access", return_value=True)
    def test_router_called_dest_exists(self, mock_access, mock_exists, mock_router):
        invariant_validation("mv", "", "src", "dst")
        mock_router.assert_called_once_with("mv", "", "src", "dst")

    @patch("logging.Logger.error")
    @patch("pathlib.Path.exists", side_effect=OSError("Boom"))
    def test_oserror(self, mock_exists, mock_err):
        invariant_validation("ls", "", ".", "")
        mock_err.assert_called_once()
        self.assertIn("OSError", mock_err.call_args[0][0])


if __name__ == "__main__":
    unittest.main()
