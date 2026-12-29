class Solution:
    def findMaxAverage(self, arr, k):
        best = cur = sum(arr[:k])
        start = 0
        for i in range(k,len(arr)):
            cur += arr[i]-arr[i-k]
            if cur>best: best,start = cur,i-k+1
        return start
