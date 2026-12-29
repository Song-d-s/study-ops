class Solution:
    def beautifulPartitions(self, s, k, minLength):
        prime = '2357'
        n = len(s)
        if s[0] not in prime or s[-1] in prime or k*minLength>n:
            return 0
        cuts = [0]+[i for i in range(1,n) if s[i-1] not in prime and s[i] in prime]+[n]
        dp = [1]+[0]*n
        for _ in range(k):
            nxt = [0]*(n+1)
            total = j = 0
            for end in cuts:
                while cuts[j]<=end-minLength:
                    total += dp[cuts[j]]
                    j += 1
                nxt[end] = total%1000000007
            dp = nxt
        return dp[n]
