#!/bin/bash
echo "Debugging example"
A=10
B=20
C=$(expr "$A" + "$B")
echo "Sum = $C"
