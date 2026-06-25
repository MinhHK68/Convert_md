@echo off
:: Convert_md -- Update Extension ID in Native Host Manifest
:: Run this after loading the extension in Chrome and copying your Extension ID

echo.
echo  ==========================================
echo    Convert_md - Update Extension ID
echo  ==========================================
echo.
echo  Find your Extension ID at: chrome://extensions
echo  (Make sure Developer mode is ON)
echo.

set /p EXT_ID="  Paste Extension ID here: "

if "%EXT_ID%"=="" (
    echo.
    echo  [!!] No ID entered. Exiting.
    pause
    exit /b 1
)

echo.
echo  Updating manifest with ID: %EXT_ID%

powershell -ExecutionPolicy Bypass -NoProfile -Command ^
    "$p = '%LOCALAPPDATA%\Convert_md\com.convert_md.host.json';" ^
    "if (-not (Test-Path $p)) { Write-Host '[!!] Manifest not found. Run install-windows.bat first.' -ForegroundColor Red; exit 1 };" ^
    "$j = Get-Content $p -Raw | ConvertFrom-Json;" ^
    "$j.allowed_origins = @('chrome-extension://%EXT_ID%/');" ^
    "$j | ConvertTo-Json -Depth 3 | Set-Content $p -Encoding UTF8;" ^
    "Write-Host '[OK] Manifest updated successfully.' -ForegroundColor Green;" ^
    "Write-Host '[OK] Path:' $p -ForegroundColor Gray"

echo.
echo  Reload the extension in Chrome, then test via:
echo  Popup -^> Settings -^> Local/Native -^> Test Connection
echo.
pause
