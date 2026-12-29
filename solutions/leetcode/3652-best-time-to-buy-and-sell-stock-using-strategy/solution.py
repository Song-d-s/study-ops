class Solution:
    def maxProfit(self, prices, strategy, k):
        from itertools import accumulate
        p = list(accumulate(prices,initial=0))
        profit = list(accumulate((x*y for x,y in zip(prices,strategy)),initial=0))
        gain = max(p[i]-p[i-k//2]-profit[i]+profit[i-k] for i in range(k,len(p)))
        return profit[-1]+max(0,gain)
