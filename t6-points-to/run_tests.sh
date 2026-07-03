#!/bin/bash
export PYTHONHASHSEED=0
if [ $# -eq 0 ]
  then
    TARGET="discover"
  else
    TARGET=$1
fi
venv/bin/python -m unittest $TARGET
