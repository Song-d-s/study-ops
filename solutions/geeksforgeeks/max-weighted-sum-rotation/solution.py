class Solution:
    def maxSum(self, arr):
        s = sum(arr)
        best = cur = sum(i*x for i,x in enumerate(arr))
        for x in arr:
            cur += len(arr)*x-s
            best = max(best,cur)
        return best
