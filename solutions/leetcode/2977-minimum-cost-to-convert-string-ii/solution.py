class Solution:
    def minimumCost(self, source, target, original, changed, cost):
        from collections import defaultdict
        groups = defaultdict(set)
        for s in original+changed:
            groups[len(s)].add(s)
        inf = float('inf')
        d = {x:{y:inf for y in g} for g in groups.values() for x in g}
        for x,y,w in zip(original,changed,cost):
            d[x][y] = min(d[x][y],w)
        for g in groups.values():
            for k in g:
                for i in g:
                    if d[i][k]<inf:
                        for j in g:
                            d[i][j] = min(d[i][j],d[i][k]+d[k][j])
        n = len(source)
        dp = [0]+[inf]*n
        for i in range(n):
            if dp[i]==inf:
                continue
            if source[i]==target[i]:
                dp[i+1] = min(dp[i+1],dp[i])
            for size,g in groups.items():
                j = i+size
                if j<=n and source[i:j] in g and target[i:j] in g:
                    dp[j] = min(dp[j],dp[i]+d[source[i:j]][target[i:j]])
        return dp[n] if dp[n]<inf else -1
