class Solution:
    def maxProfit(self, prices, k):
        if k>=len(prices)//2:
            return sum(max(0,y-x) for x,y in zip(prices,prices[1:]))
        profit=[0]*len(prices)
        for _ in range(k):
            best=-prices[0]
            for i in range(1,len(prices)):
                old=profit[i]
                profit[i]=max(profit[i-1],prices[i]+best)
                best=max(best,old-prices[i])
        return profit[-1]
