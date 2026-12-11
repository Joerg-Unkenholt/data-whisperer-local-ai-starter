@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 goto missing
py -3.12 -V >nul 2>nul
if errorlevel 1 goto missing
py -3.12 -m local_ai %*
set "RC=%ERRORLEVEL%"
if not "%RC%"=="0" pause
exit /b %RC%
:missing
echo Python 3.12 is required for this launcher. See README.de.md.
pause
exit /b 1
