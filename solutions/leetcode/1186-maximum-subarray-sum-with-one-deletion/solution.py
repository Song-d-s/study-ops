class Solution:
    def maximumSum(self,arr):
        keep=best=arr[0]
        drop=-float('inf')
        for x in arr[1:]:
            drop=max(keep,drop+x)
            keep=max(x,keep+x)
            best=max(best,keep,drop)
        return best
