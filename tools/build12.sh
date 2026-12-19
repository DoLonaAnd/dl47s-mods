#!/bin/bash
# usage: build12.sh <projectdir>   (compiles src -> out against the 1.12.2 skeleton)
cd "$1" && rm -rf out/com && mkdir -p out && javac -encoding UTF-8 --release 8 -nowarn -cp /home/claude/f12/mcsrg.jar:/home/claude/lib12/out -d out $(find src -name '*.java') 2>&1 | grep -v "Picked up\|^warning\|^Note"
