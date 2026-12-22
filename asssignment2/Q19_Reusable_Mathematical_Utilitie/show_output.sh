#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -Wall -c mathutils.c -o mathutils.o'
gcc -Wall -c mathutils.c -o mathutils.o
echo '$ ar rcs libmathutils.a mathutils.o'
ar rcs libmathutils.a mathutils.o
echo '$ ar -t libmathutils.a'
ar -t libmathutils.a
echo '$ gcc -Wall app.c -L. -lmathutils -o app_static'
gcc -Wall app.c -L. -lmathutils -o app_static
echo '$ ./app_static'
./app_static
echo '$ ls -l libmathutils.a app_static'
ls -l libmathutils.a app_static
