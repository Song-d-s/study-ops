class Solution:
    def shortestDistanceAfterQueries(self, n, queries):
        nxt = {i:i+1 for i in range(n-1)}
        ans = []
        for a,b in queries:
            if a in nxt and nxt[a]<b:
                i = nxt[a]
                while i<b:
                    i = nxt.pop(i)
                nxt[a] = b
            ans.append(len(nxt))
        return ans
