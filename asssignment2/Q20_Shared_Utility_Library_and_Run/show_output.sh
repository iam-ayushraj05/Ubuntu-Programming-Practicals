#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ gcc -Wall -fPIC -c sharedutils.c -o sharedutils.o'
gcc -Wall -fPIC -c sharedutils.c -o sharedutils.o
echo '$ gcc -shared -o libsharedutils.so sharedutils.o'
gcc -shared -o libsharedutils.so sharedutils.o
echo '$ gcc -Wall app.c -L. -lsharedutils -o app_noRpath'
gcc -Wall app.c -L. -lsharedutils -o app_noRpath
echo '$ ./app_noRpath'
./app_noRpath
echo '$ ldd app_noRpath | grep sharedutils'
ldd app_noRpath | grep sharedutils
echo '$ LD_LIBRARY_PATH=. ./app_noRpath'
LD_LIBRARY_PATH=. ./app_noRpath
echo '$ gcc -Wall app.c -L. -lsharedutils -Wl,-rpath,'"'"'$ORIGIN'"'"' -o app_rpath'
gcc -Wall app.c -L. -lsharedutils -Wl,-rpath,'$ORIGIN' -o app_rpath
echo '$ ldd app_rpath | grep sharedutils'
ldd app_rpath | grep sharedutils
echo '$ ./app_rpath'
./app_rpath
