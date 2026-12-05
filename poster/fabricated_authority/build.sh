#!/bin/sh
set -eu
cd "$(dirname "$0")"
/opt/homebrew/bin/python3 render.py
/opt/homebrew/bin/python3 selfcheck.py
