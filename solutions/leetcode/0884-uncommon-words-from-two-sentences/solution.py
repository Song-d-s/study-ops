class Solution:
    def uncommonFromSentences(self, s1, s2):
        from collections import Counter
        counts = Counter(s1.split() + s2.split())
        return [w for w, n in counts.items() if n == 1]
