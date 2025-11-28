from pathlib import Path
from modules.bug_detect.detector import detect_bugs

def test_problem_sample_detects_issues():
    proj = Path(__file__).resolve().parents[1]
    code = (proj / "data" / "input" / "sample.py").read_text(encoding="utf-8")
    issues = detect_bugs(code)
    assert isinstance(issues, dict)
    # at least one TODO, one bad indentation and at least one unused variable expected
    assert issues.get("todo_comments")
    assert issues.get("bad_indentation")
    assert issues.get("unused_variables")
