#!/usr/bin/env python3

import shutil
import subprocess
import re
import csv
import argparse
import os

parser = argparse.ArgumentParser(
    prog='complexity',
    description='Utility that outputs csv file with complexity of functions'
)

OUTPUT_PATH_DEFAULT = "complexity.csv"
parser.add_argument("-o", "--output_path", help=f"Path to store resulting csv file (defaults to {OUTPUT_PATH_DEFAULT})", default=OUTPUT_PATH_DEFAULT)

args = parser.parse_args()

pmccabe_path = shutil.which("pmccabe")
git_path = shutil.which("git")

git_ls_files_result = subprocess.run([git_path, "ls-files", "*.cpp", "*.hpp", "*.h", "*.c"], capture_output=True, text=True)
files = git_ls_files_result.stdout.split("\n")[:-1]

pmccabe_result = subprocess.run([pmccabe_path, *files], capture_output=True, text=True)
pmccabe_file_results = pmccabe_result.stdout.split("\n")[:-1]
pmccabe_file_results = [
    e.split("\t")
    for e in pmccabe_file_results
]
pmccabe_file_results = [
    [e[0], e[-1]]
    for e in pmccabe_file_results
]

source_location_pattern = r"([^(]+)[(](\d+)[)]: (.+)"
source_location_regexp = re.compile(source_location_pattern)

os.makedirs(os.path.dirname(args.output_path), exist_ok=True)
with open(args.output_path, "w") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["path", "line", "function name", "complexity"])

    for pmccabe_file_result in pmccabe_file_results:
        complexity = int(pmccabe_file_result[0])
        source_location = pmccabe_file_result[1]
        path, line, function_name = source_location_regexp.match(source_location).group(1, 2, 3)
        writer.writerow([path, line, function_name, complexity])
