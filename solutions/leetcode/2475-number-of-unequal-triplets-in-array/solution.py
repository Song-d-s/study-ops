class Solution:
    def unequalTriplets(self, nums):
        from collections import Counter
        before = total = 0
        for count in Counter(nums).values():
            total += before * count * (len(nums) - before - count)
            before += count
        return total
