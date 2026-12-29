class Solution:
    def minToggle(self, arr):
        best = cur = arr.count(0)
        for x in arr:
            cur += 2*x-1
            best = min(best,cur)
        return best
