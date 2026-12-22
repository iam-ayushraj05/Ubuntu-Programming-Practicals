#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -c add.s -o add.o'
gcc -c add.s -o add.o
echo '$ objdump -d add.o'
objdump -d add.o
echo '$ gcc -Wall main.c add.o -o addprog'
gcc -Wall main.c add.o -o addprog
echo '$ ./addprog'
./addprog
