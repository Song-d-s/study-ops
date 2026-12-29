class Solution:
    def waysToReachStair(self, k):
        from math import comb
        ans = 0
        for j in range(33):
            d = (1<<j)-k
            if 0<=d<=j+1:
                ans += comb(j+1,d)
        return ans
