@echo off
REM Run the Parking GUI using the venv python (no PowerShell activation needed)
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
    .venv\Scripts\python.exe run_parking_ui.py
) else (
    echo Virtual environment not found. Create it with: python -m venv .venv
)
pause
