class Solution:
    def getSum(self, arr):
        from math import factorial
        n = len(arr)
        return sum(arr)*factorial(n-1)*((10**n-1)//9)
