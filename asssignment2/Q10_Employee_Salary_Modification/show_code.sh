#!/bin/bash
cd "$(dirname "$0")"
clear
for f in salary.c; do echo "===== $f ====="; cat -n "$f"; echo; done
