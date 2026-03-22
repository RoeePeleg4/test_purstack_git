"""
my_script — PurStack script template
=====================================
Replace this docstring with what your script measures.

HOW TO USE
----------
1. Edit calculate_score() below with your own logic.
2. Upload this file via Add Script → Executable file.
3. Give it a clear name, e.g. "my_metric".
4. An index is created for you automatically.
5. In the index calc code write:
       return int(float(script_output['my_metric']))
   Set Min / Max to match your score range.

RULES
-----
- Use return_score(value) to send the result back — never print() to stdout.
- Use log("message") for any debug / progress output.
- Return any int or float from calculate_score().
"""

import os
import sys
from purstack import resolve_repo_path, return_score, log


# ---------------------------------------------------------------------------
# Directories to always skip when walking the repo
# ---------------------------------------------------------------------------
SKIP_DIRS = {
    "node_modules", ".git", "__pycache__", "dist", "build",
    ".venv", "venv", "env", "vendor", "target", ".next",
}


# ---------------------------------------------------------------------------
# YOUR METRIC — edit only this function
# ---------------------------------------------------------------------------

def calculate_score(repo_path: str) -> float:
    """
    Analyse the repository and return a numeric score.

    Replace the example body with your own logic.
    The value can be anything: a file count, a line count,
    a percentage, an output from an external tool, etc.
    """

    # Example: count all files, skipping non-source directories.
    # Replace this with your own analysis.
    count = 0
    for dirpath, dirnames, filenames in os.walk(repo_path):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        count += len(filenames)

    return count


# ---------------------------------------------------------------------------
# Entry point — do not modify below this line
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    repo_name = sys.argv[1] if len(sys.argv) > 1 else ""

    repo_path = resolve_repo_path(repo_name)

    log(f"[my_script] analysing '{repo_name}' at: {repo_path}")

    score = calculate_score(repo_path)

    log(f"[my_script] score = {score}")

    return_score(3)