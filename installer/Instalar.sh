#!/bin/bash
set -e
cd -- "$(dirname -- "$(readlink -f -- "$0")")"
if ! python3 -c 'import tkinter' 2>/dev/null; then
  pkexec apt-get install -y python3-tk
fi
exec python3 instalador.py
