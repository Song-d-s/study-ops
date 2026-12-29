class Solution:
    def kthSmallest(self, n, m, k):
        n,m=sorted((n,m))
        lo,hi=1,k
        while lo<hi:
            x=(lo+hi)//2
            a=x//m
            count=a*m+sum(x//j for j in range(a+1,min(n,x)+1))
            if count>=k: hi=x
            else: lo=x+1
        return lo
