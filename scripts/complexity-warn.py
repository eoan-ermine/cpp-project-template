#!/usr/bin/env python3

import argparse
import csv
import sys

parser = argparse.ArgumentParser(
    prog='complexity-warn',
    description='Linter that prints an error if complexity of any functions is above some value'
)

COMPLEXITY_PATH_DEFAULT = "complexity.csv"
parser.add_argument("-c", "--complexity-path", help=f"Path to to the csv with function complexities (defaults to {COMPLEXITY_PATH_DEFAULT})", default=COMPLEXITY_PATH_DEFAULT)
MAX_ACCEPTABLE_COMPLEXITY_DEFAULT = 20
parser.add_argument("-m", "--max-acceptable-complexity", help=f"Max acceptable complexity value (defaults to {MAX_ACCEPTABLE_COMPLEXITY_DEFAULT})", default=MAX_ACCEPTABLE_COMPLEXITY_DEFAULT)

args = parser.parse_args()

has_violation = False
with open(args.complexity_path, "r") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        if int(row["complexity"]) > int(args.max_acceptable_complexity):
            print("Complexity of {function} in {path} at line {line} is above than max acceptable complexity: {complexity} > {max_complexity}".format(function=row["function name"], path=row["path"], line=row["line"], complexity=row["complexity"], max_complexity=args.max_acceptable_complexity))
            has_violation = True

if has_violation:
    sys.exit(1)
