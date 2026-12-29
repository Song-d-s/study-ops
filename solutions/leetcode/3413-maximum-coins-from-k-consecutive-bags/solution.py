class Solution:
    def maximumCoins(self, coins, k):
        def scan(rows):
            right = total = best = 0
            for a,b,c in rows:
                end = a+k
                while right<len(rows) and rows[right][1]<end:
                    l,r,v = rows[right]
                    total += (r-l+1)*v
                    right += 1
                extra = 0
                if right<len(rows):
                    l,r,v = rows[right]
                    extra = max(0,end-l)*v
                best = max(best,total+extra)
                total -= (b-a+1)*c
            return best
        coins.sort()
        return max(scan(coins),scan([(-b,-a,c) for a,b,c in reversed(coins)]))
