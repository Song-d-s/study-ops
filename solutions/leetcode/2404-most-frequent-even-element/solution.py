class Solution:
    def mostFrequentEven(self, nums):
        from collections import Counter
        counts = Counter(x for x in nums if x % 2 == 0)
        return min(counts, key=lambda v:(-counts[v],v), default=-1)
