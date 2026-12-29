class CustomStack:
    def __init__(self,maxSize):
        self.n=maxSize
        self.a=[]
        self.inc=[]
    def push(self,x):
        if len(self.a)<self.n:
            self.a.append(x)
            self.inc.append(0)
    def pop(self):
        if not self.a: return -1
        add=self.inc.pop()
        if self.inc: self.inc[-1]+=add
        return self.a.pop()+add
    def increment(self,k,val):
        if self.a: self.inc[min(k,len(self.a))-1]+=val
