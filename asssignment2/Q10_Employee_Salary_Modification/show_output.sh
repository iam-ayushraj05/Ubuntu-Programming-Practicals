#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -Wall salary.c -o salary'
gcc -Wall salary.c -o salary
echo '$ ./salary'
./salary
