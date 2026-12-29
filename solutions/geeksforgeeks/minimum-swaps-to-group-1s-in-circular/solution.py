class Solution:
    def minSwaps(self, arr):
        k=sum(arr)
        cur=best=sum(arr[:k])
        for i,x in enumerate(arr):
            cur+=arr[(i+k)%len(arr)]-x
            best=max(cur,best)
        return k-best
