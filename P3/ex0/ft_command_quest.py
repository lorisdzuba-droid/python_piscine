# noqa
# !/usr/bin/env python3
import sys

i = len(sys.argv)
program_path = sys.argv[0]
program_path = program_path.split('/')[-1]
if i == 1:
    print("=== Command Quest ===")
    print("No arguments provided!")
    print(f"Program name: {program_path}")
    print(f"Total arguments: {i}")
if i > 1:
    print("=== Command Quest ===")
    print(f"Program name: {program_path}")
    print(f"Arguments received: {i - 1}")
    for a in range(1, i):
        print(f"Argument {a}: {sys.argv[a]}")
    print(f"Total arguments: {i}")
