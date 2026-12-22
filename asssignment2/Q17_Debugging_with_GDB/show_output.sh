#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -g -O0 gdbdemo.c -o gdbdemo'
gcc -g -O0 gdbdemo.c -o gdbdemo
echo '$ gdb -q -batch -ex '"'"'break add'"'"' -ex '"'"'run'"'"' -ex '"'"'info args'"'"' -ex '"'"'step'"'"' -ex '"'"'info locals'"'"' -ex '"'"'print sum'"'"' -ex '"'"'bt'"'"' -ex '"'"'continue'"'"' ./gdbdemo 2>&1'
gdb -q -batch -ex 'break add' -ex 'run' -ex 'info args' -ex 'step' -ex 'info locals' -ex 'print sum' -ex 'bt' -ex 'continue' ./gdbdemo 2>&1
