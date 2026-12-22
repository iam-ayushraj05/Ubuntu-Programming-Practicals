#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -Wall square.c -o square'
gcc -Wall square.c -o square
echo '$ ./square'
./square
