class Solution:
    def minimumCost(self, cost):
        return sum(x for i,x in enumerate(sorted(cost,reverse=True)) if i%3 != 2)
