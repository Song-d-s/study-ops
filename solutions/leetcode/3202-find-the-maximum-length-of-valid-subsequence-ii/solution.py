class Solution:
    def maximumLength(self, nums, k):
        dp = [[0]*k for _ in range(k)]
        for x in nums:
            r = x%k
            for j in range(k):
                dp[r][j] = dp[j][r]+1
        return max(map(max,dp))
