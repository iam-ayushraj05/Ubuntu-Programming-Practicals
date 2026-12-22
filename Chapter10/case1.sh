#!/bin/bash
echo -n "Enter a choice (1-3): "
read CH
case "$CH" in
    1) echo "One" ;;
    2) echo "Two" ;;
    3) echo "Three" ;;
    *) echo "Invalid choice" ;;
esac
