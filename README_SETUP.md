# Setup instructions

This document explains how to set up the Python development environment for the project. The repository (top-level: `code_quality_assistant/`) contains:

- `agent/`       — FSM logic and orchestration
- `modules/`     — core detection/mutation/validation modules
- `data/`        — input and output code samples
- `cli/`         — CLI entrypoint(s)
- `models/`      — pretrained ML models and `models/cache/`
- `scripts/`     — helper scripts such as `download_model.py` and `test_model.py`
- `tests/`       — unit tests

## Prerequisites
- Python 3.8 or newer installed and available on your PATH.

## Files added by this setup guide
- `requirements.txt` — Python dependencies
- `setup.sh`         — Unix/macOS setup script
- `setup.bat`        — Windows (cmd.exe) setup script
- `setup.ps1`        — Windows PowerShell setup script

## Unix / macOS (bash)
1. Make the script executable (optional):

   chmod +x setup.sh

2. Run the script:

   ./setup.sh

Use `./setup.sh --download-model` to also download the CodeT5 model after installing requirements (script will check for `scripts/download_model.py`).

## Windows (cmd.exe)
From a `cmd.exe` prompt in the repository root, run:

```
setup.bat
```

Pass `--download-model` as the first argument to also run `scripts\download_model.py` after installing requirements:

```
setup.bat --download-model
```

## Windows (PowerShell)
Run:

```
.\setup.ps1
```

Or to download the model during setup:

```
.\setup.ps1 -DownloadModel
```

## Model download
- The model download script is `scripts/download_model.py`.
- Models are cached in `models/cache/` by default (check `scripts/download_model.py` for details).

## Running tests
After activating the virtual environment run:

```
python -m pytest -q
```

If you want me to also add an example top-level `README.md` or wire these scripts into a `Makefile`/`nox` or CI job, say which you'd prefer and I will add it.
