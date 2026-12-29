class Solution:
    def mergeStones(self, stones, k):
        n = len(stones)
        if (n-1)%(k-1): return -1
        dp = [[0]*n for _ in stones]
        for i in range(n-1,-1,-1):
            for j in range(i+k-1,n):
                dp[i][j] = min(dp[i][m]+dp[m+1][j] for m in range(i,j,k-1))
                if (j-i)%(k-1)==0: dp[i][j] += sum(stones[i:j+1])
        return dp[0][-1]
