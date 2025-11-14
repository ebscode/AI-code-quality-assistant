import csv
from pathlib import Path
from datetime import datetime
from typing import Dict

LOG_FILE = Path(__file__).resolve().parents[2] / "logs" / "run_log.csv"

def log_run(ctx: Dict):
    """
    Logs FSM run results to logs/run_log.csv.
    Creates header if file doesn't exist.
    """
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    is_new = not LOG_FILE.exists()

    with LOG_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow([
                "timestamp", "input_file", "issues", "patch_origin", "validation_success", "notes"
            ])
        writer.writerow([
            datetime.now().isoformat(timespec="seconds"),
            ctx.get("input_file", "unknown"),
            str(ctx.get("issues", {})),
            ctx.get("best_patch", {}).get("patched_code_origin", "none"),
            ctx.get("validation", {}).get("success", False),
            ctx.get("validation", {}).get("notes", "")
        ])
