class Solution:
    def sumDivisibleByK(self, nums, k):
        from collections import Counter
        return sum(x*f for x,f in Counter(nums).items() if f%k == 0)
