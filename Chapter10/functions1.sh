#!/bin/bash
testFile()
{
    if [ -f "$1" ]; then
        echo "$1 is a regular file"
    else
        echo "$1 is NOT a regular file"
    fi
}

testDir()
{
    if [ -d "$1" ]; then
        echo "$1 is a directory"
    else
        echo "$1 is NOT a directory"
    fi
}

echo "Entry point here"
for A in "$@"
do
    testFile "$A"
    testDir "$A"
done
