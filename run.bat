@echo off
title Dark Flip Clock Desktop Launcher
color 0B
echo.
echo ==================================================
echo   Starting Dark Flip Clock Desktop Application...
echo ==================================================
echo.

where python >nul 2>nul
if %errorlevel% equ 0 (
python app.py
goto end
)

where py >nul 2>nul
if %errorlevel% equ 0 (
py app.py
goto end
)

echo [ERROR] Python was not found on your system.
echo Please install Python from https://www.python.org/ and check "Add Python to PATH".
echo.
pause

:end