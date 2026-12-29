class Solution:
    def minimumOperations(self, grid):
        from collections import Counter
        dp = [0]*10
        for col in zip(*grid):
            counts = Counter(col)
            dp = [len(col)-counts[x]+min(dp[:x]+dp[x+1:]) for x in range(10)]
        return min(dp)
