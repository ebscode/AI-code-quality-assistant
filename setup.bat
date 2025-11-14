@echo off
REM Windows setup script for cmd.exe (placed in code_quality_assistant) 
SETLOCAL ENABLEDELAYEDEXPANSION

set VENV_DIR=.venv

echo Creating Python virtual environment in %VENV_DIR%...
python -m venv %VENV_DIR%
if errorlevel 1 (
  echo Failed to create virtual environment. Ensure Python is on PATH.
  exit /b 1
)

echo Activating virtual environment...
call %VENV_DIR%\Scripts\activate.bat

echo Upgrading pip...
python -m pip install --upgrade pip

if exist requirements.txt (
  echo Installing requirements.txt...
  pip install -r requirements.txt
) else (
  echo No requirements.txt found; skipping pip install.
)

REM Check for optional flag
set DOWNLOAD_MODEL=false
if "%~1"=="--download-model" (
  set DOWNLOAD_MODEL=true
)

if "%DOWNLOAD_MODEL%"=="true" (
  if exist scripts\download_model.py (
    echo Running model download script...
    python scripts\download_model.py
  ) else (
    echo scripts\download_model.py not found; skipping model download.
  )
)

echo.
echo Setup complete. To activate the venv in this cmd shell run:
echo   call %VENV_DIR%\Scripts\activate.bat
echo.
echo To download the model later, run:
echo   python scripts\download_model.py

ENDLOCAL
exit /b 0