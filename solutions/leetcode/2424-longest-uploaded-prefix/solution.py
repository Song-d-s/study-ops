class LUPrefix:
    def __init__(self, n):
        self.done = set()
        self.prefix = 0

    def upload(self, video):
        self.done.add(video)
        while self.prefix+1 in self.done:
            self.prefix += 1

    def longest(self):
        return self.prefix
