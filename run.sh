#!/bin/zsh
# Sets up the virtual environment if needed, then starts the app.
# Usage: zsh run.sh

set -e                 # stop at the first command that fails
cd "$(dirname "$0")"   # work from the folder this script is in

# Build .venv if it is missing, incomplete, or was made with another Python.
if ! .venv/bin/python -c 'import sys; sys.exit(sys.version_info[:2] != (3, 13))' 2>/dev/null; then
  # python.org and Homebrew installs are not always on PATH, so look there too.
  path+=(/usr/local/bin /opt/homebrew/bin /opt/homebrew/opt/python@3.13/bin)
  if ! command -v python3.13 >/dev/null; then
    echo "Python 3.13 was not found. Install it from https://www.python.org/downloads/macos/"
    exit 1
  fi
  if ! python3.13 -c 'import tkinter' 2>/dev/null; then
    echo "This Python has no Tkinter. With Homebrew, run: brew install python-tk@3.13"
    exit 1
  fi
  echo "Setting up (first run only, needs an internet connection)..."
  python3.13 -m venv --clear .venv
fi

# Does nothing, and needs no internet, once the packages are installed.
.venv/bin/python -m pip install --quiet --disable-pip-version-check -r requirements.txt

exec .venv/bin/python main.py
