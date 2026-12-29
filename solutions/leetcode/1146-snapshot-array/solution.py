class SnapshotArray:
    def __init__(self,length):
        self.a=[[] for _ in range(length)]
        self.i=0
    def set(self,index,val):
        r=self.a[index]
        if r and r[-1][0]==self.i: r.pop()
        r.append((self.i,val))
    def snap(self):
        self.i+=1
        return self.i-1
    def get(self,index,snap_id):
        from bisect import bisect_left
        r=self.a[index]
        i=bisect_left(r,(snap_id+1,))
        return r[i-1][1] if i else 0
