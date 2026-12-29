class Solution:
    def maxSubarrayXOR(self, arr, k):
        v=0
        for x in arr[:k]: v^=x
        best=v
        for i in range(k,len(arr)):
            v^=arr[i]^arr[i-k]
            if v>best: best=v
        return best
