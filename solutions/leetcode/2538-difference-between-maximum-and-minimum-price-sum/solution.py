class Solution:
    def maxOutput(self, n, edges, price):
        adj = [[] for _ in price]
        for i,j in edges:
            adj[i].append(j)
            adj[j].append(i)
        order = [(0,-1)]
        for i,p in order:
            for j in adj[i]:
                if j!=p:
                    order.append((j,i))
        full = price[:]
        cut = [0]*n
        ans = 0
        for i,p in order[:0:-1]:
            ans = max(ans,full[i]+cut[p],cut[i]+full[p])
            full[p] = max(full[p],full[i]+price[p])
            cut[p] = max(cut[p],cut[i]+price[p])
        return ans
