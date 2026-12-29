class kStacks:
    def __init__(self, n, k):
        self.data = [None]*n
        self.top = [-1]*(k+1)
        self.free = list(range(n))
    def push(self, x, i):
        if not self.free: return
        j = self.free.pop()
        self.data[j] = x,self.top[i]
        self.top[i] = j
    def pop(self, i):
        j = self.top[i]
        if j==-1: return -1
        x,self.top[i] = self.data[j]
        self.free.append(j)
        return x
