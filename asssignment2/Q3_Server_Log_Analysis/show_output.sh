#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ chmod +x log_analyzer.sh'
chmod +x log_analyzer.sh
echo '$ ./log_analyzer.sh sample.log'
./log_analyzer.sh sample.log
echo '$ cat errors_extracted.txt'
cat errors_extracted.txt
echo '$ ./log_analyzer.sh nofile.log; echo "Exit status: $?"'
./log_analyzer.sh nofile.log; echo "Exit status: $?"
echo '$ ./log_analyzer.sh; echo "Exit status: $?"'
./log_analyzer.sh; echo "Exit status: $?"
echo '$ touch empty.log; ./log_analyzer.sh empty.log; echo "Exit status: $?"'
touch empty.log; ./log_analyzer.sh empty.log; echo "Exit status: $?"
