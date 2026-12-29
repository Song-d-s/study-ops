class Solution:
    def findLength(self, s):
        from itertools import accumulate
        p=[0]+list(accumulate(map(int,s)))
        n=len(s)
        for k in range(n//2,0,-1):
            for i in range(k,n-k+1):
                if p[i-k]+p[i+k]==2*p[i]: return 2*k
        return 0
