#!/bin/bash
cd "$(dirname "$0")"
clear
for f in sensor.c; do echo "===== $f ====="; cat -n "$f"; echo; done
