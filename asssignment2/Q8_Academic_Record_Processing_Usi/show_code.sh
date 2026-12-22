#!/bin/bash
cd "$(dirname "$0")"
clear
for f in nested.c; do echo "===== $f ====="; cat -n "$f"; echo; done
