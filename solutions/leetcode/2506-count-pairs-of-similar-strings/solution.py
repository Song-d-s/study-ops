class Solution:
    def similarPairs(self, words):
        from collections import Counter
        counts = Counter(map(frozenset, words))
        return sum(n*(n-1)//2 for n in counts.values())
