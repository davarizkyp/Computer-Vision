# PowerShell launcher for Parking GUI (use with ExecutionPolicy Bypass if needed)
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
Push-Location $ScriptDir
$py = Join-Path $ScriptDir ".venv\Scripts\python.exe"
if (Test-Path $py) {
    & "$py" run_parking_ui.py
} else {
    Write-Host "Virtual environment not found. Create it with: python -m venv .venv"
}
Read-Host -Prompt "Press Enter to exit"
Pop-Location
