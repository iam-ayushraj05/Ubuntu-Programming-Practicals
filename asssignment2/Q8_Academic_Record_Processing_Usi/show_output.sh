#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -Wall nested.c -o nested'
gcc -Wall nested.c -o nested
echo '$ printf '"'"'102\n'"'"' | ./nested'
printf '102\n' | ./nested
echo '$ printf '"'"'999\n'"'"' | ./nested'
printf '999\n' | ./nested
