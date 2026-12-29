class Solution:
    def minCost(self, heights, cost):
        total = sum(cost)
        cur = 0
        for h,c in sorted(zip(heights,cost)):
            cur += c
            if 2*cur >= total: break
        return sum(abs(v-h)*w for v,w in zip(heights,cost))
