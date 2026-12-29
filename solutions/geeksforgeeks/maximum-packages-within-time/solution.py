class Solution:
    def maxPackages(self, arr, totalTime):
        k = min(len(arr),totalTime)
        best = cur = sum(arr[:k])
        for i in range(k,len(arr)):
            cur += arr[i]-arr[i-k]
            best = max(best,cur)
        return best
