import sys
import re
from pathlib import Path

SUPPORTED = {
    ".py": "Python",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".lua": "Lua",
    ".java": "Java",
    ".c": "C",
    ".cpp": "C++",
    ".cs": "C#",
    ".go": "Go",
    ".rs": "Rust"
}

def analyze(file):
    path = Path(file)

    if not path.exists():
        print("File not found.")
        return

    language = SUPPORTED.get(path.suffix)

    if not language:
        print("Unsupported language.")
        return

    code = path.read_text()

    print(f"\nDevFix analyzing {language}...")
    print(f"File: {path.name}")
    print(f"Lines: {len(code.splitlines())}")

    if not code.strip():
        print("Warning: File is empty.")
        return

    if language == "Python":
        try:
            import ast
            ast.parse(code)
            print("No Python syntax errors found.")
        except SyntaxError as e:
            print(f"Syntax Error on line {e.lineno}: {e.msg}")
            print("Tip: Check indentation, brackets, and punctuation.")
    else:
        print("Basic analysis complete.")
        print("For full diagnostics, use the language compiler.")

    if code.count("(") != code.count(")"):
        print("Warning: Parentheses may be unmatched.")

    if code.count("{") != code.count("}"):
        print("Warning: Braces may be unmatched.")

    if code.count("[") != code.count("]"):
        print("Warning: Square brackets may be unmatched.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python devfix.py filename")
    else:
        analyze(sys.argv[1])
