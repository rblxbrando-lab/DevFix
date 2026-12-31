import sys
import ast
import shutil
import subprocess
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


def check_brackets(code):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    quote = None
    escaped = False
    in_comment = False
    line = 1

    for char in code:
        if char == "\n":
            line += 1
            in_comment = False
            continue

        if in_comment:
            continue

        if quote:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == quote:
                quote = None
            continue

        if char == "#":
            in_comment = True
        elif char in ("'", '"', "`"):
            quote = char
        elif char in "([{":
            stack.append((char, line))
        elif char in ")]}":
            if not stack:
                return f"Unexpected '{char}' on line {line}"

            opening, opening_line = stack.pop()

            if opening != pairs[char]:
                return f"Mismatched '{char}' on line {line}"

    if quote:
        return "Unclosed string."

    if stack:
        opening, opening_line = stack[-1]
        return f"Unclosed '{opening}' from line {opening_line}"

    return None


def check_javascript(path):
    if not shutil.which("node"):
        return "Node.js is not installed. Full JavaScript checking unavailable."

    try:
        result = subprocess.run(
            ["node", "--check", str(path)],
            capture_output=True,
            text=True,
            timeout=15
        )

        if result.returncode == 0:
            return "JavaScript syntax: No errors found."

        return "JavaScript syntax error:\n" + result.stderr.strip()

    except subprocess.TimeoutExpired:
        return "JavaScript analysis timed out."


def analyze(file):
    path = Path(file)

    if not path.is_file():
        print("Error: File not found.")
        return

    language = SUPPORTED.get(path.suffix.lower())

    if not language:
        print("Error: Unsupported file extension.")
        return

    try:
        code = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        print(f"Error reading file: {error}")
        return

    print(f"\nDevFix analyzing {language}...")
    print(f"File: {path.name}")
    print(f"Lines: {len(code.splitlines())}")

    if not code.strip():
        print("Warning: File is empty.")
        return

    if language == "Python":
        try:
            ast.parse(code)
            print("Python syntax: No errors found.")
        except SyntaxError as error:
            print(f"Syntax error on line {error.lineno}: {error.msg}")

    elif language == "JavaScript":
        print(check_javascript(path))

    else:
        print("Basic structural analysis only.")
        print("Full syntax diagnostics are not yet available.")

    bracket_error = check_brackets(code)

    if bracket_error:
        print(f"Structural warning: {bracket_error}")
    else:
        print("Bracket structure: No obvious mismatches found.")

    print("\nAnalysis complete.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python devfix.py filename")
    else:
        analyze(sys.argv[1])
