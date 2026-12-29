class Solution:
    def maxEvenOdd(self, arr):
        best = cur = 1
        for i in range(1,len(arr)):
            cur = cur+1 if (arr[i]^arr[i-1])&1 else 1
            best = max(best,cur)
        return best
