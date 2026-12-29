class Solution:
    def minDeletion(self, s, k):
        from collections import Counter
        return sum(sorted(Counter(s).values(),reverse=True)[k:])
