#!/bin/sh

if [[ ! -z "$1" ]]
then
    git rm "$1" 2> /dev/null
    rm -rf .git/modules/"$1" 2> /dev/null
    rm -rf "$1" 2> /dev/null
else
    git rm public/* 2> /dev/null
    rm -rf .git/modules/* 2> /dev/null
    rm -rf public/* 2> /dev/null
    touch public/public.json
fi
git add . 
git commit -m "Removed submodules"
git push