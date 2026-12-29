class Solution:
    def maxOnes(self, arr):
        gain = best = 0
        for x in arr:
            gain = max(0,gain+1-2*x)
            best = max(best,gain)
        return sum(arr)+best
