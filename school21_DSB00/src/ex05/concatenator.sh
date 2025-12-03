#!/bin/bash

OUTPUT_FILE="hh_positions.csv"

HEADER_ADDED=false

for file in *.csv; do
    if [ -f "$file" ]; then
        if [ "$HEADER_ADDED" = false ]; then
            head -n 1 "$file" > "$OUTPUT_FILE"
            HEADER_ADDED=true
        fi
        tail -n +2 "$file" >> "$OUTPUT_FILE"
    fi
done

