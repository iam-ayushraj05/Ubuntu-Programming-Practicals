#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -Wall padding.c -o padding'
gcc -Wall padding.c -o padding
echo '$ ./padding'
./padding
