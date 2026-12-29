class Solution:
    def checkAlmostEquivalent(self, word1, word2):
        from collections import Counter
        a, b = Counter(word1), Counter(word2)
        return all(abs(a[c]-b[c]) <= 3 for c in a.keys() | b.keys())
