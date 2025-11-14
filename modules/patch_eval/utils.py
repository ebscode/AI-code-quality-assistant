from typing import Dict

def apply_patch(original: str, candidate: Dict) -> str:
    return candidate.get("patched_code", original)

def validate_patch(patched_code: str) -> Dict:
    try:
        exec_globals = {}
        exec(patched_code, exec_globals)
        return {"success": True, "notes": "executed without exception"}
    except Exception as e:
        return {"success": False, "notes": str(e)}

