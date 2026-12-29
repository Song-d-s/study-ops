class Solution:
    def minSwaps(self, arr):
        k = sum(arr)
        if k==0: return -1
        best = cur = sum(arr[:k])
        for i in range(k,len(arr)):
            cur += arr[i]-arr[i-k]
            best = max(best,cur)
        return k-best
