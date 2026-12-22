#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ chmod +x broken.sh debug_demo.sh'
chmod +x broken.sh debug_demo.sh
echo '$ bash -n broken.sh; echo "Syntax check exit status: $?"'
bash -n broken.sh; echo "Syntax check exit status: $?"
echo '$ bash -n debug_demo.sh; echo "Syntax check exit status: $?"'
bash -n debug_demo.sh; echo "Syntax check exit status: $?"
echo '$ bash -x debug_demo.sh 2>&1 | head -30'
bash -x debug_demo.sh 2>&1 | head -30
echo '$ ./debug_demo.sh; echo "Final exit status: $?"'
./debug_demo.sh; echo "Final exit status: $?"
echo '$ bash -c '"'"'set -e; echo before; false; echo not_reached'"'"'; echo "Exit status with set -e: $?"'
bash -c 'set -e; echo before; false; echo not_reached'; echo "Exit status with set -e: $?"
