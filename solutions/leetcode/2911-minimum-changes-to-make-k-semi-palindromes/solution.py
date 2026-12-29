class Solution:
    def minimumChanges(self, s, k):
        from functools import cache
        n = len(s)
        cost = [[n]*(n+1) for _ in range(n)]
        for d in range(1,n//2+1):
            for size in range(2*d,n+1,d):
                for i in range(n-size+1):
                    a,b = i,i+size-d
                    v = 0
                    while a<b:
                        v += sum(x!=y for x,y in zip(s[a:a+d],s[b:b+d]))
                        a += d
                        b -= d
                    cost[i][i+size] = min(cost[i][i+size],v)
        @cache
        def dp(i,t):
            if t==1:
                return cost[i][n]
            return min(cost[i][j]+dp(j,t-1) for j in range(i+2,n-2*t+3))
        return dp(0,k)
