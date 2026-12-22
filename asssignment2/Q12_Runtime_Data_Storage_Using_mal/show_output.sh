#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -Wall dynamic_readings.c -o dynamic_readings'
gcc -Wall dynamic_readings.c -o dynamic_readings
echo '$ printf '"'"'5\n12 45 7 33 21\n'"'"' | ./dynamic_readings'
printf '5\n12 45 7 33 21\n' | ./dynamic_readings
echo '$ printf '"'"'0\n'"'"' | ./dynamic_readings'
printf '0\n' | ./dynamic_readings
