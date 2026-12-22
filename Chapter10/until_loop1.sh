#!/bin/bash
ANS=""
until [ "$ANS" = "give up" ]
do
    echo -n "Enter your answer: "
    read ANS
done
echo "Program ended"
