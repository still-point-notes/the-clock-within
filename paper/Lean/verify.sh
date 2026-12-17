#!/bin/sh
set -eu
export LEAN_PATH="$PWD${LEAN_PATH:+:$LEAN_PATH}"
lean --version
for f in Tiny Challenge Solution; do
  echo "lean -DwarningAsError=true -o $f.olean $f.lean"
  lean -DwarningAsError=true -o "$f.olean" "$f.lean"
  echo "exit status 0"
done
