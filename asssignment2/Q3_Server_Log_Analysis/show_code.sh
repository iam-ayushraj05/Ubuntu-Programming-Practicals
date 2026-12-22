#!/bin/bash
cd "$(dirname "$0")"
clear
for f in sample.log log_analyzer.sh; do echo "===== $f ====="; cat -n "$f"; echo; done
