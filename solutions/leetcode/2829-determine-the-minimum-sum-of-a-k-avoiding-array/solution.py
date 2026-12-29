class Solution:
    def minimumSum(self, n, k):
        a = min(n,k//2)
        b = n-a
        return a*(a+1)//2+b*(2*k+b-1)//2
