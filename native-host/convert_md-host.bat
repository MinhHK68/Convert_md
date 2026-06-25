@echo off
:: Convert_md Native Messaging Host — Windows .bat wrapper
:: Chrome Native Messaging requires an executable. This .bat calls the Python script.
:: Place this file at: C:\Tools\convert_md\convert_md-host.bat (or wherever you installed it)
:: Then update com.convert_md.host.json "path" to point to this .bat file.

"%~dp0python_path.txt" 2>nul
set PYTHON=python

:: Try to find python3 first, then python
where python3 >nul 2>&1 && set PYTHON=python3

:: Run the host script
"%PYTHON%" "%~dp0convert_md-host.py" %*
