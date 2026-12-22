#!/bin/bash
echo -n "Enter filename: "
read F
if [ -e "$F" ]; then
    echo "File exists"
else
    echo "File does not exist"
fi

if [ -f "$F" ]; then
    echo "Regular file"
elif [ -d "$F" ]; then
    echo "Directory"
fi

if [ -r "$F" ]; then echo "Readable"; fi
if [ -w "$F" ]; then echo "Writable"; fi
if [ -x "$F" ]; then echo "Executable"; fi
