#!/bin/bash

while true
do
    echo "Press Enter to quit."
    read -r -p "Search Keyword: " keyword
    if [[ $keyword == "" ]]; then
        break
    fi

    grep -rnoi "$keyword" --include='*.md' src/markdown | sort || true
    grep -rnoi "$keyword" --include='*.md' --include='*.ipynb' notebooks | sort || true
    grep -rnoi "$keyword" --include='*.json' src/slides | sort || true
done