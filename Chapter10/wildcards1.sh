#!/bin/bash
echo "All files:"
ls *

echo "C files:"
ls *.c 2>/dev/null

echo "Three-character filenames:"
ls ??? 2>/dev/null
