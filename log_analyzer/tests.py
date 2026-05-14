import os
import re
import sys
import unittest

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from log_analyzer.parser import parse_line
from log_analyzer.filters import ErrorIterator


def validate_password(pw):
    if len(pw) < 8:
        return False
    if not re.search(r"[A-Z]", pw):
        return False
    if not re.search(r"\d", pw):
        return False
    if not re.search(r"[!@#$%]", pw):
        return False
    return True


class TestLogAnalyzer(unittest.TestCase):
    def test_parse_valid_line(self):
        line = "2024-01-15 09:32:11 ERROR 192.168.1.1 - Disk quota exceeded"
        result = parse_line(line)
        self.assertIsNotNone(result)
        self.assertEqual(result["timestamp"], "2024-01-15 09:32:11")
        self.assertEqual(result["level"], "ERROR")
        self.assertEqual(result["ip"], "192.168.1.1")
        self.assertEqual(result["message"], "Disk quota exceeded")

    def test_parse_invalid_line(self):
        self.assertIsNone(parse_line("this is not a log line"))
        self.assertIsNone(parse_line(""))

    def test_error_iterator(self):
        lines = [
            "2024-01-15 09:32:11 ERROR 192.168.1.1 - Disk quota exceeded",
            "2024-01-15 09:33:05 INFO 10.0.0.5 - User login successful",
            "2024-01-15 09:45:30 ERROR 10.0.0.7 - Permission denied",
        ]
        result = list(ErrorIterator(lines))
        self.assertEqual(len(result), 2)
        for line in result:
            self.assertIn("ERROR", line)

    def test_password_validator(self):
        self.assertTrue(validate_password("Strong#1Pass"))
        self.assertFalse(validate_password("short1!"))
        self.assertFalse(validate_password("nouppercase1!"))
        self.assertFalse(validate_password("NoDigits!!"))
        self.assertFalse(validate_password("NoSpecial1"))


if __name__ == "__main__":
    unittest.main()
