#!/usr/bin/env bash
set -euo pipefail

# Project setup for Unix-like systems (placed in code_quality_assistant/)
# Creates a virtual environment `.venv`, activates it, and installs requirements.
# Usage: ./setup.sh [--download-model]

VENV_DIR=".venv"

echo "Creating virtual environment in ${VENV_DIR}..."
python3 -m venv "${VENV_DIR}"

echo "Activating virtual environment..."
# shellcheck source=/dev/null
source "${VENV_DIR}/bin/activate"

echo "Upgrading pip..."
pip install --upgrade pip

if [ -f requirements.txt ]; then
  echo "Installing requirements.txt..."
  pip install -r requirements.txt
else
  echo "No requirements.txt found; skipping pip install."
fi

DOWNLOAD_MODEL=false
if [ "${1:-}" = "--download-model" ]; then
  DOWNLOAD_MODEL=true
fi

if [ "$DOWNLOAD_MODEL" = true ]; then
  if [ -f scripts/download_model.py ]; then
    echo "Downloading model via scripts/download_model.py..."
    python scripts/download_model.py
  else
    echo "scripts/download_model.py not found; skipping model download."
  fi
fi

echo
echo "Setup complete. To activate the venv in this shell run:"
echo "  source ${VENV_DIR}/bin/activate"
echo
echo "To download the model later, run:"
echo "  python scripts/download_model.py"

exit 0