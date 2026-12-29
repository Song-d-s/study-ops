class Solution:
    def minDistinctFreqPair(self, nums):
        from collections import Counter
        freq = Counter(nums)
        x = min(freq)
        y = min((v for v in freq if freq[v] != freq[x]), default=None)
        return [x,y] if y is not None else [-1,-1]
