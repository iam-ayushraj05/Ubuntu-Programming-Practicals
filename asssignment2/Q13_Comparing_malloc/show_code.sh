#!/bin/bash
cd "$(dirname "$0")"
clear
for f in malloc_calloc.c; do echo "===== $f ====="; cat -n "$f"; echo; done
