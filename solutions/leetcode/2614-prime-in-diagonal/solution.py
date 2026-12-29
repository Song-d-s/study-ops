class Solution:
    def diagonalPrime(self, nums):
        from math import isqrt
        best = 0
        for i, row in enumerate(nums):
            for x in (row[i],row[-1-i]):
                if x > max(1,best) and all(x%d for d in range(2,isqrt(x)+1)):
                    best = x
        return best
