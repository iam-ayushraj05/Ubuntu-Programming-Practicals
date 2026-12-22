#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -Wall resize.c -o resize'
gcc -Wall resize.c -o resize
echo '$ printf '"'"'1 Ayush\n2 Rahul\n3 Priya\n4 Neha\n5 Kiran\n0\n'"'"' | ./resize'
printf '1 Ayush\n2 Rahul\n3 Priya\n4 Neha\n5 Kiran\n0\n' | ./resize
