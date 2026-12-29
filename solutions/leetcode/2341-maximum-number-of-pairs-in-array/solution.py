class Solution:
    def numberOfPairs(self, nums):
        from collections import Counter
        pairs = sum(n//2 for n in Counter(nums).values())
        return [pairs,len(nums)-2*pairs]
