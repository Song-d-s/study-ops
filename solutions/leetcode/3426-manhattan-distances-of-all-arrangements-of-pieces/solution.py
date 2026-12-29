class Solution:
    def distanceSum(self, m, n, k):
        from math import comb
        a = m*m*n*(n*n-1)//6
        b = n*n*m*(m*m-1)//6
        return (a+b)*comb(m*n-2,k-2)%1000000007
