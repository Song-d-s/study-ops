class Solution:
    def makeEqual(self, words):
        from collections import Counter
        counts = Counter(''.join(words))
        return all(x % len(words) == 0 for x in counts.values())
