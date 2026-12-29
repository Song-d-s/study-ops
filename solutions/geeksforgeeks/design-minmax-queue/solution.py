class SpecialQueue:
    def __init__(self):
        from collections import deque
        self.q,self.low,self.high=deque(),deque(),deque()
    def enqueue(self,x):
        self.q.append(x)
        while self.low and self.low[-1]>x: self.low.pop()
        while self.high and self.high[-1]<x: self.high.pop()
        self.low.append(x)
        self.high.append(x)
    def dequeue(self):
        if not self.q: return -1
        x=self.q.popleft()
        if self.low[0]==x: self.low.popleft()
        if self.high[0]==x: self.high.popleft()
        return x
    def getFront(self): return self.q[0] if self.q else -1
    def getMin(self): return self.low[0] if self.q else -1
    def getMax(self): return self.high[0] if self.q else -1
