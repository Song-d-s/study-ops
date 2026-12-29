class Solution:
    def numberOfPermutations(self, n, requirements):
        req = dict(requirements)
        k = req[n-1]
        dp = [1]+[0]*k
        for i in range(n):
            total = 0
            nxt = [0]*(k+1)
            for j in range(k+1):
                total += dp[j]
                if j>i:
                    total -= dp[j-i-1]
                if i not in req or req[i]==j:
                    nxt[j] = total%1000000007
            dp = nxt
        return dp[k]
