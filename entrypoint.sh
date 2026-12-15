#!/bin/sh

set -e

echo "<><><><><><><><><><><><><><><>"
echo "     PumpkinMC : Python       "
echo "          - Pygot             "
echo "<><><><><><><><><><><><><><><>"


cd /app/  # change directory so we do not need to add /app/ to python code
exec python main.py