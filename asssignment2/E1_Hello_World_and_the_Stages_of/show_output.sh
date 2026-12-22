#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -E hello.c -o hello.i'
gcc -E hello.c -o hello.i
echo '$ wc -l hello.i'
wc -l hello.i
echo '$ gcc -S hello.i -o hello.s'
gcc -S hello.i -o hello.s
echo '$ gcc -c hello.s -o hello.o'
gcc -c hello.s -o hello.o
echo '$ gcc hello.o -o hello'
gcc hello.o -o hello
echo '$ file hello.o hello'
file hello.o hello
echo '$ ls -l hello*'
ls -l hello*
echo '$ ./hello'
./hello
