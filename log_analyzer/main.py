import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from log_analyzer.parser import parse_line
from log_analyzer.reader import read_logs
from log_analyzer.filters import ErrorIterator
from log_analyzer.decorators import log_call, timer


@log_call
@timer
def analyze(filepath):
    lines = list(read_logs(filepath))
    total = len(lines)

    error_lines = list(ErrorIterator(lines))
    parsed_errors = [parse_line(line) for line in error_lines]
    parsed_errors = [p for p in parsed_errors if p is not None]

    unique_ips = sorted({entry["ip"] for entry in parsed_errors})

    print("\n--- Log Analysis Report ---")
    print("Total lines read:        ", total)
    print("Number of ERROR entries: ", len(parsed_errors))
    print("Unique IPs with errors:  ", unique_ips)
    print("\nError details:")
    for entry in parsed_errors:
        print(f"  [{entry['timestamp']}] {entry['ip']} - {entry['message']}")


if __name__ == "__main__":
    log_path = os.path.join(os.path.dirname(__file__), "sample.log")
    analyze(log_path)
