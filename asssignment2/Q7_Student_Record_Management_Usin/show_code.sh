#!/bin/bash
cd "$(dirname "$0")"
clear
for f in student_record.c; do echo "===== $f ====="; cat -n "$f"; echo; done
