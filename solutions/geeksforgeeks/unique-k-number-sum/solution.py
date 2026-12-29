class Solution:
    def combinationSum(self, n, k):
        from itertools import combinations
        return [list(c) for c in combinations(range(1,10),k) if sum(c)==n]
