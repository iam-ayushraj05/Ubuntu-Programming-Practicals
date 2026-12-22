#!/bin/bash
# Name: Ayush Raj | Registration No: 24E118A41
REPORT="system_report_$(date +%Y%m%d_%H%M%S).txt"
{
    echo "========== SYSTEM RESOURCE REPORT =========="
    echo "Name: Ayush Raj | Reg No: 24E118A41"
    echo "Username   : $(whoami)"
    echo "Hostname   : $(hostname)"
    echo "Date & Time: $(date '+%d-%m-%Y %H:%M:%S')"
    echo
    echo "---------- Memory Usage ----------"
    free -h
    echo
    echo "---------- Disk Utilization ----------"
    df -h
} > "$REPORT"
cat "$REPORT"
echo
echo "Report saved in file: $REPORT"
