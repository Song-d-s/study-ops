class Solution:
    def numEquivDominoPairs(self, dominoes):
        counts = {}
        total = 0
        for a, b in dominoes:
            key = (min(a,b), max(a,b))
            pairs = counts.get(key, 0)
            total += pairs
            counts[key] = pairs + 1
        return total
