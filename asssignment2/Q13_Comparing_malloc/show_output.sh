#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc malloc_calloc.c -o malloc_calloc'
gcc malloc_calloc.c -o malloc_calloc
echo '$ ./malloc_calloc'
./malloc_calloc
