#!/bin/bash
cd "$(dirname "$0")"
clear
for f in marks.c; do echo "===== $f ====="; cat -n "$f"; echo; done
