class Solution:
    def findLonely(self, nums):
        from collections import Counter
        freq = Counter(nums)
        return [x for x in freq if freq[x]==1 and not freq[x-1] and not freq[x+1]]
