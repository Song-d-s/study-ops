class Solution:
    def maxSub(self, arr, k):
        l = best = 0
        for r,x in enumerate(arr):
            while x-arr[l]-(r-l)>k: l += 1
            best = max(best,r-l+1)
        return best+k
