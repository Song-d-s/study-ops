class Solution:
    def minimumPossibleSum(self, n, target):
        a = min(n,target//2)
        b = n-a
        return (a*(a+1)//2+b*(2*target+b-1)//2)%1000000007
