class SpecialStack:
    def __init__(self):
        self.stack=[]
    def push(self,x):
        self.stack.append((x,max(x,self.getMax())))
    def pop(self):
        if self.stack: return self.stack.pop()[0]
        return -1
    def peek(self):
        return self.stack[-1][0] if self.stack else -1
    def getMax(self):
        return self.stack[-1][1] if self.stack else -1
    def isEmpty(self):
        return not self.stack
