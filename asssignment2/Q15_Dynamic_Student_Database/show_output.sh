#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -Wall studentdb.c -o studentdb'
gcc -Wall studentdb.c -o studentdb
echo '$ printf '"'"'1\n101 Ayush 88.5\n1\n102 Ravi 76\n1\n103 Mina 91\n3\n2\n102\n2\n999\n4\n'"'"' | ./studentdb'
printf '1\n101 Ayush 88.5\n1\n102 Ravi 76\n1\n103 Mina 91\n3\n2\n102\n2\n999\n4\n' | ./studentdb
