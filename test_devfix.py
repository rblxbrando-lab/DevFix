import unittest
from devfix import check_brackets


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

    def test_javascript_checker_exists(self):
        from devfix import check_javascript
        self.assertTrue(callable(check_javascript))


if __name__ == "__main__":
    unittest.main()
