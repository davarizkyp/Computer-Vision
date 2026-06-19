@echo off
REM CMD-safe launcher for the Parking GUI
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
    .venv\Scripts\python.exe run_parking_ui.py
) else (
    echo Virtual environment not found. Create it with: python -m venv .venv
)
pause
