#!/bin/bash
cd "$(dirname "$0")"
clear
for f in backup.sh; do echo "===== $f ====="; cat -n "$f"; echo; done
