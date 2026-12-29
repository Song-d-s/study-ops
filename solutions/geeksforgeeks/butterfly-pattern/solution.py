class Solution:
    def printButterflyPattern(self, n):
        for i in range(1,2*n):
            k=min(i,2*n-i)
            if k==n: print('*'*(2*n-1))
            else: print('*'*k+' '*(2*(n-k)-1)+'*'*k)
