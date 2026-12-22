#!/bin/bash
cd "$(dirname "$0")"
clear
for f in broken.sh debug_demo.sh; do echo "===== $f ====="; cat -n "$f"; echo; done
