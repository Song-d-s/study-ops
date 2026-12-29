class Solution:
    def minProd(self, arr):
        lo = hi = arr[0]
        for x in arr[1:]:
            v = (lo,hi,x,lo*x,hi*x)
            lo,hi = min(v),max(v)
        return lo
