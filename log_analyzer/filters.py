class ErrorIterator:
    def __init__(self, lines):
        self.lines = list(lines)
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index < len(self.lines):
            line = self.lines[self.index]
            self.index += 1
            if "ERROR" in line:
                return line
        raise StopIteration
