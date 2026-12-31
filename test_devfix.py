import unittest
from devfix import check_brackets


class TestBracketChecker(unittest.TestCase):

    def test_valid_brackets(self):
        self.assertIsNone(check_brackets("print((1 + 2))"))

    def test_unclosed_bracket(self):
        result = check_brackets("print((1 + 2)")
        self.assertIn("Unclosed", result)

    def test_unexpected_closing_bracket(self):
        result = check_brackets("print(1 + 2))")
        self.assertIn("Unexpected", result)

    def test_mismatched_brackets(self):
        result = check_brackets("([)]")
        self.assertIn("Mismatched", result)

    def test_brackets_inside_strings(self):
        self.assertIsNone(check_brackets('print("([{}])")'))

    def test_brackets_inside_comments(self):
        self.assertIsNone(check_brackets("print(1) # ([{"))

    def test_multiline_code(self):
        code = "if True:\n    print([1, 2, 3])"
        self.assertIsNone(check_brackets(code))


if __name__ == "__main__":
    unittest.main()
