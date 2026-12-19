#!/bin/bash

set -u

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

while true
do
    poetry run python src/main.py

    # 10800 seconds = 3 hours
    sleep 7200
done
