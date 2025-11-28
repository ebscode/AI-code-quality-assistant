from typing import Callable, Dict, Any, List

class SimpleFSM:
    def __init__(self, ctx: Dict[str, Any]):
        self.ctx = ctx
        self.state = "UnderstandBug"
        self.transitions = {
            "UnderstandBug": self._state_understand,
            "SearchPatch": self._state_search,
            "ApplyPatch": self._state_apply,
            "ValidatePatch": self._state_validate,
            "Done": self._state_done,
            "Fail": self._state_fail
        }

    def run(self) -> Dict[str, Any]:
        while self.state not in ("Done", "Fail"):
            handler = self.transitions.get(self.state)
            if handler is None:
                self.state = "Fail"
                break
            handler()
        return self.ctx

    def _state_understand(self):
        detect_fn: Callable[[str], Dict[str, Any]] = self.ctx.get("detect_fn")
        code: str = self.ctx.get("code", "")
        issues = detect_fn(code) if detect_fn else {}
        self.ctx["issues"] = issues
        self.state = "SearchPatch" if any(issues.values()) else "Done"

    def _state_search(self):
        gen_fn: Callable[[str, Dict[str, Any]], List[Dict]] = self.ctx.get("generate_fn")
        code: str = self.ctx.get("code", "")
        issues: Dict[str, Any] = self.ctx.get("issues", {})
        candidates = gen_fn(code, issues) if gen_fn else []
        self.ctx["candidates"] = candidates
        self.state = "ApplyPatch" if candidates else "Fail"

    def _state_apply(self):
        apply_fn: Callable[[str, Dict], str] = self.ctx.get("apply_fn")
        code: str = self.ctx.get("code", "")
        candidates: List[Dict] = self.ctx.get("candidates", [])
        applied = [apply_fn(code, cand) if apply_fn else code for cand in candidates]
        self.ctx["applied"] = applied
        self.state = "ValidatePatch"

    def _state_validate(self):
        validate_fn: Callable[[str], Dict[str, Any]] = self.ctx.get("validate_fn")
        applied: List[str] = self.ctx.get("applied", [])
        results = []
        for patched in applied:
            res = validate_fn(patched) if validate_fn else {"success": False}
            results.append(res)
            if res.get("success"):
                # Try to find origin from candidates
                best_origin = "validated"
                candidates = self.ctx.get("candidates", [])
                for cand in candidates:
                    cand_code = cand.get("patched_code") if isinstance(cand, dict) else None
                    if cand_code == patched:
                        best_origin = cand.get("patched_code_origin", "heuristic")
                        break
                self.ctx["best_patch"] = {
                    "patched_code": patched,
                    "patched_code_origin": best_origin
                }
                self.ctx["validation"] = res
                self.state = "Done"
                return
        self.ctx["validation"] = {"success": False, "details": results}
        self.state = "Fail"

    def _state_done(self):
        pass

    def _state_fail(self):
        pass
