#!/bin/bash

INPUT_FILE="../ex03/hh_positions.csv"

HEADER=$(head -n 1 "$INPUT_FILE")

tail -n +2 "$INPUT_FILE" | while IFS=',' read -r id created_at name has_test alternate_url; do
    DATE=${created_at:0:10}

    OUTPUT_FILE="hh_positions_${DATE}.csv"

    if [ ! -f "$OUTPUT_FILE" ]; then
        echo "$HEADER" > "$OUTPUT_FILE"
    fi

    echo "$id,$created_at,$name,$has_test,$alternate_url" >> "$OUTPUT_FILE"
done
