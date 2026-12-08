#!/bin/bash
# Compatible with the Bash version supplied by macOS.
cd -- "$(dirname -- "$0")" || exit 1
export PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR="$PWD/.mplconfig"
fail() {
    printf '\nERROR: %s\n' "$1"
    read -r -p "Press Return to close... " answer
    exit 1
}
[ "$(uname -s)" = Darwin ] || fail "This launcher is for macOS. Use Launch.bat on Windows."
[ -f GUI.py ] || fail "GUI.py is missing. Keep all project files together."
PYTHON_EXE=""
if [ -f python_path.txt ]; then
    IFS= read -r PYTHON_EXE < python_path.txt
fi
if [ ! -x "$PYTHON_EXE" ]; then
    printf 'Starting first-time setup...\n'
    BASE_PYTHON=""
    # Finder has a limited PATH. Cover python.org and both Homebrew locations.
    for candidate in /Library/Frameworks/Python.framework/Versions/Current/bin/python3 /opt/homebrew/bin/python3 /usr/local/bin/python3 "$(command -v python3)"; do
        [ -x "$candidate" ] || continue
        # Avoid Apple's development-tools stub and its installation prompt.
        [ "$candidate" = /usr/bin/python3 ] && continue
        if "$candidate" -B -c 'import sys, tkinter, venv; assert sys.version_info >= (3,10)' >/dev/null 2>&1; then
            BASE_PYTHON="$candidate"
            break
        fi
    done
    if [ -z "$BASE_PYTHON" ]; then
        printf 'Python with Tkinter was not found.\n'
        printf 'Install the standard universal2 Python 3.13 package from python.org (Intel or Apple Silicon).\n'
        printf 'Installation changes your Mac and requires your approval in the installer.\n'
        read -r -p "Open the official download page? [y/N] " answer
        case "$answer" in y|Y) open 'https://www.python.org/downloads/macos/' ;; esac
        fail "After installing Python, run Launch.command again."
    fi
    "$BASE_PYTHON" -B setup_environment.py || fail "First-time setup failed. See the details above."
    IFS= read -r PYTHON_EXE < python_path.txt
fi
printf 'Launching OpenCV Image Studio...\n'
"$PYTHON_EXE" -B GUI.py || fail "Application failed. Remove python_path.txt to repeat setup; for a broken environment also remove .venv."
