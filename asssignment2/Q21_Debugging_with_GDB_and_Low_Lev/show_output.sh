#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -g -O0 buggy.c -o buggy'
gcc -g -O0 buggy.c -o buggy
echo '$ ./buggy'
./buggy
echo '$ gdb -q -batch -ex '"'"'break average'"'"' -ex '"'"'run'"'"' -ex '"'"'info args'"'"' -ex '"'"'print total / count'"'"' -ex '"'"'print (float)total / count'"'"' -ex '"'"'next'"'"' -ex '"'"'print avg'"'"' ./buggy 2>&1'
gdb -q -batch -ex 'break average' -ex 'run' -ex 'info args' -ex 'print total / count' -ex 'print (float)total / count' -ex 'next' -ex 'print avg' ./buggy 2>&1
echo '$ gcc -Wall -g fixed.c fastadd.s -o fixed'
gcc -Wall -g fixed.c fastadd.s -o fixed
echo '$ ./fixed'
./fixed
