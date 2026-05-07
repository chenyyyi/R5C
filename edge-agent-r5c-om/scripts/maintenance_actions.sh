#!/bin/bash
case $1 in
    "optimize_ram") sync && echo 3 > /proc/sys/vm/drop_caches ;;
    *) echo "Usage: $0 {optimize_ram}" ;;
esac
