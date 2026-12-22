#!/bin/bash
cd "$(dirname "$0")"
clear
for f in math.h math.c main.c Makefile; do echo "===== $f ====="; cat -n "$f"; echo; done
