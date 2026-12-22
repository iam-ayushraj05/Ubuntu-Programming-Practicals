#!/bin/bash
cd "$(dirname "$0")"
clear
for f in add.s main.c; do echo "===== $f ====="; cat -n "$f"; echo; done
