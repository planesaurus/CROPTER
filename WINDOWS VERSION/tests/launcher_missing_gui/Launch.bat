@echo off
setlocal DisableDelayedExpansion
title OpenCV Image Studio
cd /d "%~dp0"
set "PYTHONDONTWRITEBYTECODE=1"
set "MPLCONFIGDIR=%CD%\.mplconfig"
if not exist "GUI.py" (
    echo ERROR: GUI.py is missing. Keep all project files together.
    goto failed
)
if not exist "python_path.txt" goto setup
set "PYTHON_EXE="
set /p "PYTHON_EXE="<"python_path.txt"
if not defined PYTHON_EXE goto setup
if exist "%PYTHON_EXE%" goto launch
:setup
echo Starting first-time setup...
set "PY=py -3"
%PY% -c "import sys; assert sys.version_info >= (3,10)" >nul 2>&1
if not errorlevel 1 goto dependencies
set "PY=python"
%PY% -c "import sys; assert sys.version_info >= (3,10)" >nul 2>&1
if not errorlevel 1 goto dependencies
echo Python 3.10 or newer was not found.
echo Python installation changes this computer and needs your permission.
choice /c YN /n /m "Install Python 3.13 for this user using winget? [Y/N] "
if errorlevel 2 goto manual
where winget >nul 2>&1
if errorlevel 1 goto manual
winget install --id Python.Python.3.13 --exact --scope user --accept-package-agreements --accept-source-agreements
if errorlevel 1 goto manual
set PY="%LOCALAPPDATA%\Programs\Python\Python313\python.exe"
%PY% -c "import sys; assert sys.version_info >= (3,10)" >nul 2>&1
if errorlevel 1 goto manual
:dependencies
if not exist "setup_environment.py" (
    echo ERROR: setup_environment.py is missing.
    goto failed
)
%PY% -B setup_environment.py
if errorlevel 1 goto failed
set /p "PYTHON_EXE="<"python_path.txt"
:launch
echo Launching OpenCV Image Studio...
"%PYTHON_EXE%" -B GUI.py
if errorlevel 1 (
    echo ERROR: Application failed. Read the error above.
    echo Remove python_path.txt to repeat setup. For a broken environment also remove .venv.
    goto failed
)
exit /b 0
:manual
echo Install Python from https://www.python.org/downloads/windows/ with Tcl/Tk enabled.
echo Then run Launch.bat again.
:failed
pause
exit /b 1
