#!/bin/bash
# Name: Ayush Raj | Registration No: 24E118A41
echo "Name: Ayush Raj | Reg No: 24E118A41"
LOG="$1"

if [ $# -ne 1 ]; then echo "Usage: $0 <logfile>"; exit 1; fi
if [ ! -f "$LOG" ]; then echo "ERROR: '$LOG' is not a file / does not exist."; exit 2; fi
if [ ! -r "$LOG" ]; then echo "ERROR: '$LOG' is not readable."; exit 3; fi
if [ ! -s "$LOG" ]; then echo "ERROR: '$LOG' is empty."; exit 4; fi

TOTAL=$(wc -l < "$LOG")
ERRORS=$(grep -c "ERROR" "$LOG")
WARNS=$(grep -c "WARNING" "$LOG")
grep "ERROR" "$LOG" > errors_extracted.txt

{
    echo "========== LOG SUMMARY REPORT =========="
    echo "Log file        : $LOG"
    echo "Total lines     : $TOTAL"
    echo "ERROR messages  : $ERRORS"
    echo "WARNING messages: $WARNS"
    echo "--- Recurring errors (count  message) ---"
    grep "ERROR" "$LOG" | cut -d' ' -f4- | sort | uniq -c | sort -rn
    echo "Error entries saved in: errors_extracted.txt"
} | tee summary_report.txt
