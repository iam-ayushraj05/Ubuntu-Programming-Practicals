#!/bin/bash
# Name: Ayush Raj | Registration No: 24E118A41
echo "Name: Ayush Raj | Reg No: 24E118A41"
SRC="$1"
DEST="${2:-$HOME/backups}"

if [ -z "$SRC" ]; then
    echo "Usage: $0 <source_dir> [backup_dir]"; exit 1
fi
if [ ! -d "$SRC" ]; then
    echo "ERROR: Source directory '$SRC' does not exist."; exit 2
fi
mkdir -p "$DEST" || { echo "ERROR: Cannot create backup directory '$DEST'."; exit 3; }

STAMP=$(date +%Y%m%d_%H%M%S)
TARGET="$DEST/backup_$(basename "$SRC")_$STAMP"

if cp -r "$SRC" "$TARGET"; then
    if diff -r "$SRC" "$TARGET" > /dev/null; then
        echo "SUCCESS: Backup verified -> $TARGET"; exit 0
    else
        echo "ERROR: Verification failed - backup differs from source."; exit 4
    fi
else
    echo "ERROR: Backup copy failed."; exit 5
fi
