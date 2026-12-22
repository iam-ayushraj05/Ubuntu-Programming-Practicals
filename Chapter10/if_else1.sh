#!/bin/bash
echo -n "Enter a number: "
read N
if [ "$N" -gt 0 ]; then
    echo "Positive number"
elif [ "$N" -lt 0 ]; then
    echo "Negative number"
else
    echo "Zero"
fi
