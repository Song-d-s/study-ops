class Solution:
    def minCuttingCost(self, n, m, k):
        return k*max(0,max(n,m)-k)
