#!/bin/sh
cd "$(dirname "$0")" || exit 1
command -v python3 >/dev/null || { echo "Install Python 3 first. See START-HERE.txt. / Zainstaluj Python 3. Zobacz START-HERE.txt."; exit 1; }
python3 setup_tv.py
echo "Press Enter to close. / Naciśnij Enter, aby zamknąć."
read -r reply
