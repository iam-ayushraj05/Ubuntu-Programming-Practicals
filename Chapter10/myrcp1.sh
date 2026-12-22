#!/bin/bash

cpf2f()
{
    if [ ! -e "$1" ]; then
        echo "No such source file: $1"
        return 1
    fi

    if [ "$1" -ef "$2" ]; then
        echo "Never copy a file to itself"
        return 1
    fi

    if [ -L "$1" ]; then
        echo "Copying symbolic link: $1"
        cp -P "$1" "$2"
    else
        cp -p "$1" "$2"
    fi
}

cpf2d()
{
    local DEST="$2/$(basename "$1")"
    cpf2f "$1" "$DEST"
}

cpd2d()
{
    if [ ! -d "$1" ] || [ ! -d "$2" ]; then
        echo "Both source and destination must be directories"
        return 1
    fi

    local SRC
    SRC=$(realpath "$1")
    local DST
    DST=$(realpath "$2")

    if [ "$SRC" = "$DST" ]; then
        echo "Cannot copy directory into itself"
        return 1
    fi

    case "$DST/" in
        "$SRC/"*)
            echo "Cannot copy directory into its descendant"
            return 1
            ;;
    esac

    mkdir -p "$DST/$(basename "$SRC")"
    cp -a "$SRC/." "$DST/$(basename "$SRC")/"
}

if [ "$#" -lt 2 ]; then
    echo "Usage: ./23_myrcp.sh source destination"
    exit 1
fi

N=$#
LAST="${!N}"

for ((i=1; i<N; i++))
do
    eval "SRC=\${$i}"

    if [ ! -e "$SRC" ] && [ ! -L "$SRC" ]; then
        echo "Source does not exist: $SRC"
        exit 1
    fi

    if [ -d "$SRC" ]; then
        if [ "$N" -ne 3 ]; then
            echo "Directory copying requires one source and one destination"
            exit 1
        fi
        cpd2d "$SRC" "$LAST" || exit 1
    elif [ -d "$LAST" ]; then
        cpf2d "$SRC" "$LAST" || exit 1
    else
        if [ "$N" -ne 2 ]; then
            echo "Multiple sources require a destination directory"
            exit 1
        fi
        cpf2f "$SRC" "$LAST" || exit 1
    fi
done
