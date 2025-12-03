#!/bin/bash

FILE_NAME="../ex01/hh.csv"

{ head -n 1 $FILE_NAME && tail -n +2 $FILE_NAME | sort -t ',' -k2,2 -k1,1n; } > hh_sorted.csv