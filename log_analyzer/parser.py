import re

LOG_PATTERN = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s+"
    r"(?P<level>[A-Z]+)\s+"
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\s+-\s+"
    r"(?P<message>.+)"
)


def parse_line(line):
    match = re.search(LOG_PATTERN, line)
    if not match:
        return None
    return {
        "timestamp": match.group("timestamp"),
        "level": match.group("level"),
        "ip": match.group("ip"),
        "message": match.group("message").strip(),
    }
