class Solution:
    def minimumCost(self, m, n, horizontalCut, verticalCut):
        cuts = [(x,0) for x in horizontalCut]+[(y,1) for y in verticalCut]
        parts = [1,1]
        ans = 0
        for x,d in sorted(cuts,reverse=True):
            ans += x*parts[1-d]
            parts[d] += 1
        return ans
