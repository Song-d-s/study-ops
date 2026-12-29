class Solution:
    def maxOccured(self, L, R):
        from collections import Counter
        d = Counter(L)
        d.subtract(r+1 for r in R)
        best = cur = 0
        for x in sorted(d):
            cur += d[x]
            if cur>best: best,ans = cur,x
        return ans
