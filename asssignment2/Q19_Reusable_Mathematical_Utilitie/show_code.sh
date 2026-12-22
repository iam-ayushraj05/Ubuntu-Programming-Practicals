#!/bin/bash
cd "$(dirname "$0")"
clear
for f in mathutils.h mathutils.c app.c; do echo "===== $f ====="; cat -n "$f"; echo; done
