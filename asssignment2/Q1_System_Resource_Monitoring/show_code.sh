#!/bin/bash
cd "$(dirname "$0")"
clear
for f in sysmon.sh; do echo "===== $f ====="; cat -n "$f"; echo; done
