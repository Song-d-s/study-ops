class Solution:
    def sumDigitDifferences(self, nums):
        from collections import Counter
        n = len(nums)
        total = 0
        for col in zip(*map(str,nums)):
            total += sum(x*(n-x) for x in Counter(col).values())
        return total//2
