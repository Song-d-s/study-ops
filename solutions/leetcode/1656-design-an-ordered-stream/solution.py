class OrderedStream:
    def __init__(self, n):
        self.values = [None] * (n+2)
        self.ptr = 1

    def insert(self, idKey, value):
        self.values[idKey] = value
        start = self.ptr
        while self.values[self.ptr] is not None:
            self.ptr += 1
        return self.values[start:self.ptr]
