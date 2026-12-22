#!/bin/bash
I=0
while [ "$I" -lt 10 ]
do
    echo "$I"
    I=$(expr "$I" + 1)
done
