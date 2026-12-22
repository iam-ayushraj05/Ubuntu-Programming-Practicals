#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ chmod +x run_tests.sh'
chmod +x run_tests.sh
echo '$ bash -n run_tests.sh && echo '"'"'Syntax OK'"'"''
bash -n run_tests.sh && echo 'Syntax OK'
echo '$ make'
make
echo '$ ./run_tests.sh'
./run_tests.sh
echo '$ make debug 2>&1 | head -30'
make debug 2>&1 | head -30
echo '$ make clean'
make clean
echo '$ ls'
ls
