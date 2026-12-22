#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -Wall calculator.c -o calculator'
gcc -Wall calculator.c -o calculator
echo '$ printf '"'"'12 + 8\n'"'"' | ./calculator'
printf '12 + 8\n' | ./calculator
echo '$ printf '"'"'12 - 8\n'"'"' | ./calculator'
printf '12 - 8\n' | ./calculator
echo '$ printf '"'"'12 * 8\n'"'"' | ./calculator'
printf '12 * 8\n' | ./calculator
echo '$ printf '"'"'12 / 8\n'"'"' | ./calculator'
printf '12 / 8\n' | ./calculator
echo '$ printf '"'"'12 / 0\n'"'"' | ./calculator'
printf '12 / 0\n' | ./calculator
echo '$ printf '"'"'12 %% 8\n'"'"' | ./calculator'
printf '12 %% 8\n' | ./calculator
