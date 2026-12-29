class Router:
    def __init__(self, memoryLimit):
        from collections import deque,defaultdict,Counter
        self.limit = memoryLimit
        self.queue = deque()
        self.seen = set()
        self.times = defaultdict(list)
        self.start = Counter()

    def addPacket(self, source, destination, timestamp):
        packet = (source,destination,timestamp)
        if packet in self.seen:
            return False
        if len(self.queue)==self.limit:
            self.forwardPacket()
        self.seen.add(packet)
        self.queue.append(packet)
        self.times[destination].append(timestamp)
        return True

    def forwardPacket(self):
        if not self.queue:
            return []
        packet = self.queue.popleft()
        self.seen.remove(packet)
        self.start[packet[1]] += 1
        return list(packet)

    def getCount(self, destination, startTime, endTime):
        from bisect import bisect_left,bisect_right
        times = self.times[destination]
        lo = self.start[destination]
        return bisect_right(times,endTime,lo)-bisect_left(times,startTime,lo)
