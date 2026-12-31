import ast
import sys
from pathlib import Path

def analyze_python(file_path):
    try:
        code = Path(file_path).read_text()
        ast.parse(code)
        print("✅ No syntax errors found!")
    except SyntaxError as e:
        print("❌ Syntax Error")
        print(f"Line: {e.lineno}")
        print(f"Problem: {e.msg}")
        print(f"Fix: Check your syntax near line {e.lineno}")
    except FileNotFoundError:
        print("File not found.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python devfix.py yourfile.py")
    else:
        analyze_python(sys.argv[1])
