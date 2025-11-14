<#
.SYNOPSIS
PowerShell setup for project (placed in code_quality_assistant).
Usage: .\setup.ps1 [-DownloadModel]
#>

param(
  [switch]$DownloadModel
)

$VenvDir = ".venv"

Write-Host "Creating virtual environment in $VenvDir..."
python -m venv $VenvDir
if ($LASTEXITCODE -ne 0) {
  Write-Error "Failed to create virtual environment. Ensure Python is on PATH."
  exit 1
}

Write-Host "Upgrading pip..."
& "$VenvDir\Scripts\python.exe" -m pip install --upgrade pip

if (Test-Path "requirements.txt") {
  Write-Host "Installing requirements.txt..."
  & "$VenvDir\Scripts\pip.exe" install -r requirements.txt
} else {
  Write-Host "No requirements.txt found; skipping pip install."
}

if ($DownloadModel) {
  if (Test-Path "scripts\download_model.py") {
    Write-Host "Downloading model via scripts/download_model.py..."
    & "$VenvDir\Scripts\python.exe" scripts\download_model.py
  } else {
    Write-Host "scripts\download_model.py not found; skipping model download."
  }
}

Write-Host ""
Write-Host "Setup complete. To activate the virtual environment in PowerShell run:"
Write-Host "  . $VenvDir\Scripts\Activate.ps1"
Write-Host ""
Write-Host "To download the model later, run:"
Write-Host "  python scripts\download_model.py"

exit 0