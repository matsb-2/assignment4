import os
import sys


def read_logs(filepath):
    if not os.path.exists(filepath):
        print(f"Error: file '{filepath}' not found.", file=sys.stderr)
        return
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")
