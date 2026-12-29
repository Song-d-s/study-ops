class Solution:
    def isEqual(self, arr, queries):
        from collections import Counter
        total = sum(arr)
        if total%2: return False
        p = list(range(len(arr)+1))
        a = [0]+arr
        def find(x):
            while p[x]!=x:
                p[x]=p[p[x]]; x=p[x]
            return x
        for u,v in queries:
            x,y = find(u),find(v)
            if x==y: continue
            if a[x]<a[y]: x,y=y,x
            p[y]=x; a[x]+=a[y]; a[y]=0
        bits = 1
        for w,c in Counter(a).items():
            k = 1
            while c:
                take=min(c,k); bits |= bits<<(w*take)
                c-=take; k*=2
        return bool(bits & (1<<(total//2)))
