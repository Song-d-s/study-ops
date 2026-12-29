class Solution:
    def rowAndMaximumOnes(self, mat):
        counts = list(map(sum,mat))
        best = max(counts)
        return [counts.index(best), best]
