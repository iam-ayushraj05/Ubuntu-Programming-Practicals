#!/bin/bash
testFile()
{
    if [ -f "$1" ]; then
        return 0
    else
        return 1
    fi
}

for A in "$@"
do
    testFile "$A"
    if [ $? -eq 0 ]; then
        echo "$A is a REG file"
    else
        echo "$A is not a REG file"
    fi
done
