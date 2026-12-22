#!/bin/bash
cd "$(dirname "$0")"
clear
echo "Name: Ayush Raj | Reg No: 24E118A41"
echo '$ mkdir -p academic_docs'
mkdir -p academic_docs
echo '$ echo '"'"'Syllabus 2026'"'"' > academic_docs/syllabus.txt'
echo 'Syllabus 2026' > academic_docs/syllabus.txt
echo '$ echo '"'"'Marks sheet'"'"' > academic_docs/marks.txt'
echo 'Marks sheet' > academic_docs/marks.txt
echo '$ chmod +x backup.sh'
chmod +x backup.sh
echo '$ ./backup.sh academic_docs ./backups; echo "Exit status: $?"'
./backup.sh academic_docs ./backups; echo "Exit status: $?"
echo '$ ./backup.sh missing_dir ./backups; echo "Exit status: $?"'
./backup.sh missing_dir ./backups; echo "Exit status: $?"
echo '$ ./backup.sh; echo "Exit status: $?"'
./backup.sh; echo "Exit status: $?"
echo '$ ls backups'
ls backups
