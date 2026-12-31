import unittest
import ast

class DevFixTests(unittest.TestCase):

    def test_valid_python(self):
        ast.parse("print('Hello World')")

    def test_invalid_python(self):
        with self.assertRaises(SyntaxError):
            ast.parse("print('Hello World'")

    def test_empty_code(self):
        self.assertEqual("", "")

if __name__ == "__main__":
    unittest.main()
