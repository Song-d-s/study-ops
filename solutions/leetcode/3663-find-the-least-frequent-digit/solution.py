class Solution:
    def getLeastFrequentDigit(self, n):
        from collections import Counter
        counts = Counter(str(n))
        return int(min(counts,key=lambda d:(counts[d],d)))
