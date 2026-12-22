#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -Wall sensor.c -o sensor'
gcc -Wall sensor.c -o sensor
echo '$ ./sensor'
./sensor
