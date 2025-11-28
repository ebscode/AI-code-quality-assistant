from pathlib import Path
from agent.fsm import SimpleFSM
from modules.bug_detect.detector import detect_bugs
from modules.patch_gen.generator import generate_patches
from modules.patch_eval.utils import apply_patch, validate_patch

def test_fsm_end_to_end_on_problem_sample():
    proj = Path(__file__).resolve().parents[1]
    code = (proj / "data" / "input" / "sample.py").read_text(encoding="utf-8")
    ctx = {
        "code": code,
        "detect_fn": detect_bugs,
        "generate_fn": generate_patches,
        "apply_fn": apply_patch,
        "validate_fn": validate_patch
    }
    res = SimpleFSM(ctx).run()
    assert isinstance(res, dict)
    assert "issues" in res
    assert "candidates" in res or "applied" in res
