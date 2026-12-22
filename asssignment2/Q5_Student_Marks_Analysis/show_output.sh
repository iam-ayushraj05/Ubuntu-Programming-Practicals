#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -Wall -Wextra marks.c -o marks'
gcc -Wall -Wextra marks.c -o marks
echo '$ printf '"'"'5\n78 85 92 67 88\n'"'"' | ./marks'
printf '5\n78 85 92 67 88\n' | ./marks
echo '$ printf '"'"'3\n50 50 50\n'"'"' | ./marks'
printf '3\n50 50 50\n' | ./marks
echo '$ printf '"'"'2\n0 100\n'"'"' | ./marks'
printf '2\n0 100\n' | ./marks
echo '$ printf '"'"'3\n40 150 60\n'"'"' | ./marks'
printf '3\n40 150 60\n' | ./marks
echo '$ printf '"'"'0\n'"'"' | ./marks'
printf '0\n' | ./marks
