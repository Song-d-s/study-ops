class BookMyShow:
    def __init__(self, n, m):
        self.m = m
        self.base = b = 1<<(n-1).bit_length()
        self.total = [0]*b+[m]*n+[0]*(b-n)
        self.mx = self.total.copy()
        self.first = 0
        for i in reversed(range(1,b)):
            self.pull(i)

    def pull(self,i):
        self.total[i] = self.total[2*i]+self.total[2*i+1]
        self.mx[i] = max(self.mx[2*i],self.mx[2*i+1])

    def take(self,i,k):
        self.total[i] -= k
        self.mx[i] -= k
        i //= 2
        while i:
            self.pull(i)
            i //= 2

    def gather(self, k, maxRow):
        if self.mx[1]<k:
            return []
        i = 1
        while i<self.base:
            i = 2*i+(self.mx[2*i]<k)
        if i-self.base>maxRow:
            return []
        seat = self.m-self.total[i]
        self.take(i,k)
        return [i-self.base,seat]

    def scatter(self, k, maxRow):
        i = self.base+maxRow
        count = self.total[i]
        while i>1:
            if i%2:
                count += self.total[i-1]
            i //= 2
        if count<k:
            return False
        while k:
            i = self.base+self.first
            x = min(k,self.total[i])
            if x:
                self.take(i,x)
                k -= x
            if not self.total[i]:
                self.first += 1
        return True
