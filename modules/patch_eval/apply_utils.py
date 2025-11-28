from pathlib import Path
from typing import Dict

def save_best_patch(result: Dict, project_root: Path) -> bool:
    """
    If result contains 'best_patch' which is a string (patched file contents),
    overwrite the input file specified by result['input_file'] under project_root/data/input/.
    Returns True if file was written, False otherwise.
    """
    best = result.get("best_patch")
    if not best:
        return False
    # input_file may be a filename or relative path; resolve inside data/input
    input_file = result.get("input_file", "")
    if not input_file:
        return False
    target = project_root / "data" / "input" / input_file
    try:
        target.write_text(best, encoding="utf-8")
        return True
    except Exception:
        return False
