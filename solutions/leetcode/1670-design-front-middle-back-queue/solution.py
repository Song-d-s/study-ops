class FrontMiddleBackQueue:
    def __init__(self):
        from collections import deque
        self.l,self.r=deque(),deque()
    def balance(self):
        if len(self.l)>len(self.r)+1: self.r.appendleft(self.l.pop())
        if len(self.l)<len(self.r): self.l.append(self.r.popleft())
    def pushFront(self,val):
        self.l.appendleft(val)
        self.balance()
    def pushMiddle(self,val):
        if len(self.l)>len(self.r): self.r.appendleft(self.l.pop())
        self.l.append(val)
    def pushBack(self,val):
        self.r.append(val)
        self.balance()
    def popFront(self):
        if not self.l: return -1
        x=self.l.popleft()
        self.balance()
        return x
    def popMiddle(self):
        if not self.l: return -1
        x=self.l.pop()
        self.balance()
        return x
    def popBack(self):
        if not self.l: return -1
        x=(self.r or self.l).pop()
        self.balance()
        return x
