class Solution:
    def captureForts(self, forts):
        prev = None
        best = 0
        for i, x in enumerate(forts):
            if x:
                if prev is not None and x != forts[prev]:
                    best = max(best, i-prev-1)
                prev = i
        return best
