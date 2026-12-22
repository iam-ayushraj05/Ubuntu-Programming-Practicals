#!/bin/bash
cd "$(dirname "$0")"
clear
for f in name.c; do echo "===== $f ====="; cat -n "$f"; echo; done
