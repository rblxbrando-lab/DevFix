import unittest
from unittest.mock import patch, Mock
from devfix import check_brackets, check_javascript


class TestBracketChecker(unittest.TestCase):

    def test_valid_brackets(self):
        self.assertIsNone(check_brackets("print((1 + 2))"))

    def test_unclosed_bracket(self):
        self.assertIn("Unclosed", check_brackets("print((1 + 2)"))

    def test_unexpected_closing_bracket(self):
        self.assertIn("Unexpected", check_brackets("print(1 + 2))"))

    def test_mismatched_brackets(self):
        self.assertIn("Mismatched", check_brackets("([)]"))

    def test_brackets_inside_strings(self):
        self.assertIsNone(check_brackets('print("([{}])")'))

    def test_brackets_inside_comments(self):
        self.assertIsNone(check_brackets("print(1) # ([{"))

    def test_multiline_code(self):
        code = "if True:\n    print([1, 2, 3])"
        self.assertIsNone(check_brackets(code))


class TestJavaScriptAnalyzer(unittest.TestCase):

    @patch("devfix.shutil.which", return_value=None)
    def test_missing_node(self, mock_which):
        result = check_javascript("example.js")
        self.assertIn("Node.js is not installed", result)

    @patch("devfix.subprocess.run")
    @patch("devfix.shutil.which", return_value="/usr/bin/node")
    def test_valid_javascript(self, mock_which, mock_run):
        mock_run.return_value = Mock(returncode=0, stderr="")
        result = check_javascript("example.js")
        self.assertIn("No errors found", result)

    @patch("devfix.subprocess.run")
    @patch("devfix.shutil.which", return_value="/usr/bin/node")
    def test_invalid_javascript(self, mock_which, mock_run):
        mock_run.return_value = Mock(
            returncode=1,
            stderr="SyntaxError: Unexpected token"
        )
        result = check_javascript("example.js")
        self.assertIn("SyntaxError", result)

    @patch("devfix.subprocess.run")
    @patch("devfix.shutil.which", return_value="/usr/bin/node")
    def test_javascript_timeout(self, mock_which, mock_run):
        import subprocess
        mock_run.side_effect = subprocess.TimeoutExpired("node", 15)
        result = check_javascript("example.js")
        self.assertIn("timed out", result)


if __name__ == "__main__":
    unittest.main()
