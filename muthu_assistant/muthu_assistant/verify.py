"""
verify.py - Checks all .py files for syntax errors and verifies the folder structure.
Run: py verify.py
"""
import ast
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))

EXPECTED_FILES = [
    "run.py",
    "requirements.txt",
    "config.json",
    "run.bat",
    "README.md",
    os.path.join("muthu", "__init__.py"),
    os.path.join("muthu", "core", "__init__.py"),
    os.path.join("muthu", "core", "assistant.py"),
    os.path.join("muthu", "core", "speech.py"),
    os.path.join("muthu", "skills", "__init__.py"),
    os.path.join("muthu", "skills", "datetime_skill.py"),
    os.path.join("muthu", "skills", "weather.py"),
    os.path.join("muthu", "skills", "calculator.py"),
    os.path.join("muthu", "skills", "web_search.py"),
    os.path.join("muthu", "skills", "jokes.py"),
    os.path.join("muthu", "skills", "system_control.py"),
    os.path.join("muthu", "skills", "news.py"),
    os.path.join("muthu", "utils", "__init__.py"),
    os.path.join("muthu", "utils", "helpers.py"),
]

print("=" * 55)
print("  MUTHU ASSISTANT - VERIFICATION")
print("=" * 55)

# 1. Check all expected files exist
print("\n[1] Checking file structure...")
missing = []
for rel in EXPECTED_FILES:
    full = os.path.join(ROOT, rel)
    exists = os.path.isfile(full)
    status = "FOUND  " if exists else "MISSING"
    print(f"  {status}  {rel}")
    if not exists:
        missing.append(rel)

# 2. Syntax-check all .py files
print("\n[2] Syntax checking all .py files...")
syntax_errors = []
py_files = []
for dirpath, _, filenames in os.walk(ROOT):
    for fname in filenames:
        if fname.endswith(".py") and fname != "verify.py":
            py_files.append(os.path.join(dirpath, fname))

for fpath in sorted(py_files):
    rel = os.path.relpath(fpath, ROOT)
    with open(fpath, "r", encoding="utf-8") as fh:
        src = fh.read()
    try:
        ast.parse(src)
        print(f"  OK      {rel}")
    except SyntaxError as e:
        print(f"  SYNTAX ERROR  {rel}  →  {e}")
        syntax_errors.append(rel)

# 3. Summary
print("\n" + "=" * 55)
if missing or syntax_errors:
    if missing:
        print(f"  MISSING FILES    : {len(missing)}")
    if syntax_errors:
        print(f"  SYNTAX ERRORS   : {len(syntax_errors)}")
    print("=" * 55)
    sys.exit(1)
else:
    print("  ALL CHECKS PASSED - Muthu is ready to run!")
    print("  Double-click run.bat or type: py run.py")
    print("=" * 55)
