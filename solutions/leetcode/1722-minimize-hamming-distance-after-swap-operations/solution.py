class Solution:
    def minimumHammingDistance(self,source,target,allowedSwaps):
        from collections import Counter
        p=list(range(len(source)))
        def root(i):
            while i!=p[i]:
                p[i]=p[p[i]]
                i=p[i]
            return i
        for a,b in allowedSwaps: p[root(a)]=root(b)
        c=Counter((root(i),x) for i,x in enumerate(source))
        d=Counter((root(i),x) for i,x in enumerate(target))
        return sum((c-d).values())
