from modules.patch_eval.logger import log_run



from pathlib import Path
from agent.fsm import SimpleFSM
from modules.bug_detect.detector import detect_bugs
from modules.patch_gen.generator import generate_patches
from modules.patch_eval.utils import apply_patch, validate_patch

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


if __name__ == "__main__":
    main()
