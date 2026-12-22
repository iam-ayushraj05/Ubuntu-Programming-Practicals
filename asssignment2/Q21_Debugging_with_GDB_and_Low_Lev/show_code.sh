#!/bin/bash
cd "$(dirname "$0")"
clear
for f in buggy.c fastadd.s fixed.c; do echo "===== $f ====="; cat -n "$f"; echo; done
