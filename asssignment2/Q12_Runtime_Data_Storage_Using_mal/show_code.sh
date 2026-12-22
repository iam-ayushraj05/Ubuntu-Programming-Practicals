#!/bin/bash
cd "$(dirname "$0")"
clear
for f in dynamic_readings.c; do echo "===== $f ====="; cat -n "$f"; echo; done
