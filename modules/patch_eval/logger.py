import csv
from pathlib import Path
from datetime import datetime

def log_run(ctx: dict):
    log_path = Path("logs/run_log.csv")
    log_path.parent.mkdir(parents=True, exist_ok=True)
    is_new = not log_path.exists()

    with log_path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow([
                "timestamp", "input_file", "issues", "patch_origin", "patch_preview", "validation_success"
            ])

        input_file = ctx.get("input_file", "unknown")
        issues = ctx.get("issues", {})
        validation = ctx.get("validation", {})
        best_patch = ctx.get("best_patch")

        # Safely extract patch origin and preview
        if isinstance(best_patch, dict):
            patch_origin = best_patch.get("patched_code_origin", "none")
            patch_preview = best_patch.get("patched_code", "")[:80].replace("\n", " ")
        else:
            patch_origin = "none"
            patch_preview = str(best_patch)[:80].replace("\n", " ")

        writer.writerow([
            datetime.now().isoformat(timespec="seconds"),
            input_file,
            str(issues),
            patch_origin,
            patch_preview,
            validation.get("success", False)
        ])
