#!/bin/bash
cd "$(dirname "$0")"
clear
for f in student.h student.c main.c test_input.txt Makefile run_tests.sh; do echo "===== $f ====="; cat -n "$f"; echo; done
