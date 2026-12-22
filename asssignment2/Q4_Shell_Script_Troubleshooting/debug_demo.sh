#!/bin/bash
# Name: Ayush Raj | Registration No: 24E118A41
echo "Name: Ayush Raj | Reg No: 24E118A41"
trap 'echo "TRAP: a command failed near line $LINENO"' ERR

echo "Step 1: copying a file that does not exist (will fail)"
cp missing_file.txt /tmp/
echo "Exit status of cp = $?"

echo "Step 2: handling the failure properly"
if ! cp missing_file.txt /tmp/ 2>/dev/null; then
    echo "Handled: file missing, creating it now"
    touch missing_file.txt
fi
cp missing_file.txt /tmp/ && echo "Copy succeeded after fix"
rm -f missing_file.txt /tmp/missing_file.txt
echo "Script completed"
exit 0
