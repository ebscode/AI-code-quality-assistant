from typing import Dict, List

def detect_bugs(code: str) -> Dict[str, List[str]]:
    issues = {"unused_variables": [], "bad_indentation": [], "todo_comments": []}
    lines = code.splitlines()
    for i, line in enumerate(lines, start=1):
        if "=" in line and "==" not in line and not line.strip().startswith("#"):
            var = line.split("=", 1)[0].strip()
            tail = "\n".join(lines[i:])
            if var and var not in tail:
                issues["unused_variables"].append(var)
        if line.startswith(" ") and (len(line) - len(line.lstrip(" "))) % 4 != 0:
            issues["bad_indentation"].append(f"line {i}")
        if "TODO" in line.upper():
            issues["todo_comments"].append(f"line {i}")
    return issues
