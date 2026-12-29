class Solution:
    def wordBreak(self, dict, s):
        n = len(s)
        words = set(dict)
        dp = [[] for _ in range(n+1)]
        dp[n] = ['']
        reachable = {0}
        for i in range(n):
            if i in reachable:
                for w in words:
                    if s.startswith(w,i): reachable.add(i+len(w))
        for i in range(n-1,-1,-1):
            if i not in reachable: continue
            for w in words:
                if s.startswith(w,i):
                    for tail in dp[i+len(w)]:
                        dp[i].append(w+' '+tail if tail else w)
        return dp[0]
