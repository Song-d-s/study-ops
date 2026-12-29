class Solution:
    def leastAvg(self, k, arr):
        best = cur = sum(arr[:k])
        pos = 1
        for i in range(k,len(arr)):
            cur += arr[i]-arr[i-k]
            if cur < best: best,pos = cur,i-k+2
        return pos
