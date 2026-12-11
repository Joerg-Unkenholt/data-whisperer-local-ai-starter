@echo off
setlocal
cd /d "%~dp0"
set "PYTHON_MANAGER_AUTOMATIC_INSTALL=false"
py -3.12 -c "import sys; sys.exit(sys.version_info < (3,12))" >nul 2>nul
if not errorlevel 1 goto py312
py -3 -c "import sys; sys.exit(sys.version_info < (3,12))" >nul 2>nul
if not errorlevel 1 goto py3
python -c "import sys; sys.exit(sys.version_info < (3,12))" >nul 2>nul
if not errorlevel 1 goto python

echo Python 3.12 oder neuer fehlt / Python 3.12 or newer is required.
echo Installiere Python von der offiziellen Seite und starte diese Datei erneut.
echo Install Python from the official website, then run this file again.
choice /C JN /N /M "Downloadseite oeffnen / Open download page? [J/N] "
if errorlevel 2 goto missing
start "" "https://www.python.org/downloads/"
:missing
pause
exit /b 1

:py312
py -3.12 -m local_ai --setup --language de %*
goto finish
:py3
py -3 -m local_ai --setup --language de %*
goto finish
:python
python -m local_ai --setup --language de %*
:finish
set "RC=%ERRORLEVEL%"
if not "%RC%"=="0" pause
exit /b %RC%
