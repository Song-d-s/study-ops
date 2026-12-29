class Solution:
    def minCost(self, startPos, homePos, rowCosts, colCosts):
        cost = 0
        for a,b,prices in zip(startPos,homePos,(rowCosts,colCosts)):
            step = 1 if b>a else -1
            cost += sum(prices[i] for i in range(a+step,b+step,step))
        return cost
