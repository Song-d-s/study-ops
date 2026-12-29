class Solution:
    def maxGoodNumber(self, nums):
        from itertools import permutations
        return max(int(''.join(bin(x)[2:] for x in p),2) for p in permutations(nums))
