class Solution:
    def maxNumberOfAlloys(self, n, k, budget, composition, stock, cost):
        best = 0
        for recipe in composition:
            lo,hi = best,min(stock)+budget+1
            while lo+1<hi:
                mid = (lo+hi)//2
                if sum(max(0,r*mid-s)*c for r,s,c in zip(recipe,stock,cost))<=budget:
                    lo = mid
                else:
                    hi = mid
            best = lo
        return best
