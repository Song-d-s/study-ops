class Solution:
    def maxlenSquare(self, k, mat):
        import numpy as np
        a=np.array(mat,dtype=np.int64)
        p=np.pad(a,((1,0),(1,0))).cumsum(0).cumsum(1)
        def valid(d):
            return (p[d:,d:]+p[:-d,:-d]-p[d:,:-d]-p[:-d,d:]).min()<=k
        lo,hi=0,min(a.shape)
        if a.min()<0:
            for d in range(hi,0,-1):
                if valid(d): return d
            return 0
        while lo<hi:
            mid=(lo+hi+1)//2
            if valid(mid): lo=mid
            else: hi=mid-1
        return lo
