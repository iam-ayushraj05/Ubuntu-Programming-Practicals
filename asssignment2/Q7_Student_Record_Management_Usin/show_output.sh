#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -Wall student_record.c -o student_record'
gcc -Wall student_record.c -o student_record
echo '$ printf '"'"'2\n101\nAyush Raj\n80 75 90\n102\nRavi Kumar\n35 40 28\n'"'"' | ./student_record'
printf '2\n101\nAyush Raj\n80 75 90\n102\nRavi Kumar\n35 40 28\n' | ./student_record
