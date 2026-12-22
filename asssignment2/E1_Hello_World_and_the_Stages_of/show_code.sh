#!/bin/bash
cd "$(dirname "$0")"
clear
for f in hello.c; do echo "===== $f ====="; cat -n "$f"; echo; done
