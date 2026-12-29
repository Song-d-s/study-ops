class TimeMap:
    def __init__(self):
        self.data={}
    def set(self,key,value,timestamp):
        self.data.setdefault(key,[]).append((timestamp,value))
    def get(self,key,timestamp):
        from bisect import bisect_left
        a=self.data.get(key,[])
        i=bisect_left(a,(timestamp+1,))
        return a[i-1][1] if i else ''
