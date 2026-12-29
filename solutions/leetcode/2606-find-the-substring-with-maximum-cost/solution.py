class Solution:
    def maximumCostSubstring(self, s, chars, vals):
        cost = dict(zip(chars,vals))
        best = run = 0
        for x in s:
            run = max(0,run+cost.get(x,ord(x)-96))
            best = max(best,run)
        return best
