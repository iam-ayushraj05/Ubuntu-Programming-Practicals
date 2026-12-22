#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc name.c'
gcc name.c
echo '$ ls a.out'
ls a.out
echo '$ gcc name.c -o name_prog'
gcc name.c -o name_prog
echo '$ gcc name.c -o ayush_raj'
gcc name.c -o ayush_raj
echo '$ gcc -Wall name.c -o reg_24E118A41'
gcc -Wall name.c -o reg_24E118A41
echo '$ ./a.out'
./a.out
echo '$ ./name_prog'
./name_prog
echo '$ ./ayush_raj'
./ayush_raj
echo '$ ./reg_24E118A41'
./reg_24E118A41
echo '$ ls -l a.out name_prog ayush_raj reg_24E118A41'
ls -l a.out name_prog ayush_raj reg_24E118A41
