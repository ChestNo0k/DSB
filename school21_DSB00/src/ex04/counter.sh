#!/bin/bash

INPUT_FILE="../ex03/hh_positions.csv"
OUTPUT_FILE="hh_uniq_positions.csv"
TEMP_FILE="temp_counts.txt"

echo '"name","count"' > "$OUTPUT_FILE"

declare -A counts

{
    IFS=','  
    read  

    while read -r id created_at name has_test alternate_url; do
        name=${name//\"/}

        if [[ $name == *"Junior"* ]] && [[ $name == *"Middle"* ]] && [[ $name == *"Senior"* ]]; then
            counts["Junior/Middle/Senior"]=$((counts["Junior/Middle/Senior"] + 1))
        elif [[ $name == *"Junior"* ]] && [[ $name == *"Middle"* ]]; then
            counts["Junior/Middle"]=$((counts["Junior/Middle"] + 1))
        elif [[ $name == *"Junior"* ]] && [[ $name == *"Senior"* ]]; then
            counts["Junior/Senior"]=$((counts["Junior/Senior"] + 1))
        elif [[ $name == *"Middle"* ]] && [[ $name == *"Senior"* ]]; then
            counts["Middle/Senior"]=$((counts["Middle/Senior"] + 1))
        elif [[ $name == *"Junior"* ]]; then
            counts["Junior"]=$((counts["Junior"] + 1))
        elif [[ $name == *"Middle"* ]]; then
            counts["Middle"]=$((counts["Middle"] + 1))
        elif [[ $name == *"Senior"* ]]; then
            counts["Senior"]=$((counts["Senior"] + 1))
        fi
    done
} < "$INPUT_FILE"

for name in "${!counts[@]}"; do
    echo "\"$name\",\"${counts[$name]}\"" >> "$TEMP_FILE"
done

sort -t',' -k2,2nr "$TEMP_FILE" >> "$OUTPUT_FILE"

rm "$TEMP_FILE"
