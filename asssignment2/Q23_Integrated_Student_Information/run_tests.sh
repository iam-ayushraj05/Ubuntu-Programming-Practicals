#!/bin/bash
# Name: Ayush Raj | Registration No: 24E118A41
echo "Name: Ayush Raj | Reg No: 24E118A41"
PASS=0; FAIL=0
make clean > /dev/null && make || { echo "BUILD FAILED"; exit 1; }

./sis < test_input.txt > test_output.txt

check() {   # $1 = text to look for, $2 = description
    if grep -q "$1" test_output.txt; then echo "PASS: $2"; PASS=$((PASS+1))
    else echo "FAIL: $2"; FAIL=$((FAIL+1)); fi
}
check "Record added"        "records inserted"
check "Capacity increased"  "database grew automatically (realloc)"
check "Duplicate roll"      "duplicate roll number rejected"
check "Record found"        "search finds existing record"
check "Report written"      "report generated"
if [ -s report.txt ]; then echo "PASS: report.txt created"; PASS=$((PASS+1)); else echo "FAIL: report.txt missing"; FAIL=$((FAIL+1)); fi

echo "-----------------------------------"
echo "Tests passed: $PASS   Tests failed: $FAIL"
echo "---------- report.txt ----------"
cat report.txt
[ $FAIL -eq 0 ]
