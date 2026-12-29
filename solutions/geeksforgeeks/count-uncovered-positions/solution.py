class Solution:
    def countUncovered(self, n, ranges):
        end = 0
        for l,r in sorted(ranges):
            n -= max(0,r-max(end,l-1))
            end = max(end,r)
        return n
