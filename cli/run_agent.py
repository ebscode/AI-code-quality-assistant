from pathlib import Path
import os
from agent.fsm import SimpleFSM
from modules.bug_detect.detector import detect_bugs
from modules.patch_gen.generator import generate_patches
from modules.patch_eval.utils import apply_patch, validate_patch
from modules.patch_eval.logger import log_run
from modules.patch_eval.apply_utils import save_best_patch

PROJ_ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJ_ROOT / "data" / "input" / "sample.py"

def main():
    code = INPUT_FILE.read_text(encoding="utf-8")
    ctx = {
        "code": code,
        "input_file": str(INPUT_FILE.name),
        "detect_fn": detect_bugs,
        "generate_fn": generate_patches,
        "apply_fn": apply_patch,
        "validate_fn": validate_patch
    }

    fsm = SimpleFSM(ctx)
    result = fsm.run()
    print("FSM result:", result)
    log_run(result)

    # optionally auto-apply a validated best patch when AUTO_APPLY is set
    if os.environ.get("AUTO_APPLY", "").lower() in ("1", "true", "yes"):
        applied = save_best_patch(result, PROJ_ROOT)
        if applied:
            print(f"Auto-applied best patch to data/input/{result.get('input_file')}")
        else:
            print("AUTO_APPLY set but no valid best_patch found; nothing written.")

if __name__ == "__main__":
    main()
