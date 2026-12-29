class Solution:
    def minValidStrings(self, words, target):
        from collections import deque
        adj = [{}]
        depth = [0]
        link = [0]
        for s in words:
            v = 0
            for c in s:
                if c not in adj[v]:
                    adj[v][c] = len(adj)
                    adj.append({})
                    depth.append(depth[v]+1)
                    link.append(0)
                v = adj[v][c]
        q = deque(adj[0].values())
        while q:
            i = q.popleft()
            for c,j in adj[i].items():
                f = link[i]
                while f and c not in adj[f]:
                    f = link[f]
                link[j] = adj[f].get(c,0)
                q.append(j)
        dp = [0]
        i = 0
        for c in target:
            while i and c not in adj[i]:
                i = link[i]
            i = adj[i].get(c,0)
            if not i:
                return -1
            dp.append(dp[-depth[i]]+1)
        return dp[-1]
