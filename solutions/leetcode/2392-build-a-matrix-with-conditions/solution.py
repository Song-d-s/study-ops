class Solution:
    def buildMatrix(self, k, rowConditions, colConditions):
        def order(edges):
            adj = [[] for _ in range(k+1)]
            deg = [0]*(k+1)
            for a,b in edges:
                adj[a].append(b)
                deg[b] += 1
            q = [i for i in range(1,k+1) if not deg[i]]
            for i in q:
                for j in adj[i]:
                    deg[j] -= 1
                    if not deg[j]:
                        q.append(j)
            return q
        rows,cols = order(rowConditions),order(colConditions)
        if len(rows)!=k or len(cols)!=k:
            return []
        ans = [[0]*k for _ in rows]
        pos = {v:i for i,v in enumerate(cols)}
        for i,v in enumerate(rows):
            ans[i][pos[v]] = v
        return ans
