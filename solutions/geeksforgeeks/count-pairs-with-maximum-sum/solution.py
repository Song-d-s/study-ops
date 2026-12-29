class Solution:
    def maximumSum(self, arr):
        if len(arr)<2: return 0
        m = max(arr)
        c = arr.count(m)
        if c>1: return c*(c-1)//2
        return arr.count(max(x for x in arr if x<m))
