#!/bin/bash

INPUT_FILE="../ex02/hh_sorted.csv"
OUTPUT_FILE="hh_positions.csv"

head -n 1 "$INPUT_FILE" > "$OUTPUT_FILE"

python3 - <<END
import csv

input_file = "$INPUT_FILE"
output_file = "$OUTPUT_FILE"

with open(input_file, 'r') as infile, open(output_file, 'w', newline='') as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    writer.writerow(next(reader))

    for row in reader:
        name = row[2]
        has_junior = "Junior" in name
        has_middle = "Middle" in name
        has_senior = "Senior" in name

        if has_junior and has_middle and has_senior:
            new_name = "Junior/Middle/Senior"
        elif has_junior and has_middle:
            new_name = "Junior/Middle"
        elif has_junior and has_senior:
            new_name = "Junior/Senior"
        elif has_middle and has_senior:
            new_name = "Middle/Senior"
        elif has_junior:
            new_name = "Junior"
        elif has_middle:
            new_name = "Middle"
        elif has_senior:
            new_name = "Senior"
        else:
            new_name = "-"
        writer.writerow([row[0], row[1], new_name, row[3], row[4]])
END
