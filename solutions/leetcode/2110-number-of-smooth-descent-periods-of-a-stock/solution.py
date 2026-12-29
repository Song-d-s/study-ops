class Solution:
    def getDescentPeriods(self, prices):
        total = run = 0
        for i,x in enumerate(prices):
            run = run+1 if i and prices[i-1]==x+1 else 1
            total += run
        return total
