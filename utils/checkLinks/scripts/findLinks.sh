#!/bin/sh

if [[ ! -z "$1" ]]
then
    if [[ ! -e "$1" ]]
    then
        echo "Invalid target path."
        > utils/checkLinks/scripts/links.txt
    else
        grep -rnoE "\[.*\]\([^#][^ ]*\)" --include='*.md' "$1" > utils/checkLinks/scripts/links.txt || true
    fi
else
    grep -rnoE "\[.*\]\([^#][^ ]*\)" --include='*.md' src/markdown > utils/checkLinks/scripts/links.txt || true
    grep -rnoE "\[.*\]\([^#][^ ]*\)" --include='*.md' notebooks/exercises >> utils/checkLinks/scripts/links.txt || true
fi