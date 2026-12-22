#!/bin/bash
cd "$(dirname "$0")"
clear
for f in sharedutils.h sharedutils.c app.c; do echo "===== $f ====="; cat -n "$f"; echo; done
