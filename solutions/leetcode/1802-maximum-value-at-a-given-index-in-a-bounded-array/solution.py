class Solution:
    def maxValue(self,n,index,maxSum):
        def side(x,k):
            d=min(x-1,k)
            return d*(2*x-d-1)//2+k-d
        l,r=1,maxSum
        while l<r:
            m=(l+r+1)//2
            if m+side(m,index)+side(m,n-index-1)>maxSum: r=m-1
            else: l=m
        return l
