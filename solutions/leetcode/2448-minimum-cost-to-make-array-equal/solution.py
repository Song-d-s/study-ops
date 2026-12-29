class Solution:
    def minCost(self, nums, cost):
        total = sum(cost)
        prefix = 0
        for x,w in sorted(zip(nums,cost)):
            prefix += w
            if prefix*2>=total:
                break
        return sum(abs(v-x)*w for v,w in zip(nums,cost))
