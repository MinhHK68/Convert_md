@echo off
:: Convert_md — Quick Windows Setup Script
:: Double-click this file to install the native host on Windows

echo.
echo  ==========================================
echo    Convert_md - Windows Quick Installer
echo  ==========================================
echo.

:: Run PowerShell installer
powershell -ExecutionPolicy Bypass -File "%~dp0native-host\install.ps1"

echo.
pause
