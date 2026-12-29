class Solution:
    def minimumScore(self, nums, edges):
        n = len(nums)
        adj = [[] for _ in nums]
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        xor = nums[:]
        sub = [1<<i for i in range(n)]
        order = [(0,-1)]
        for i,p in order:
            for j in adj[i]:
                if j!=p:
                    order.append((j,i))
        for i,p in order[:0:-1]:
            xor[p] ^= xor[i]
            sub[p] |= sub[i]
        best = float('inf')
        for i in range(1,n):
            for j in range(1,i):
                a,b = xor[i],xor[j]
                if sub[i]>>j&1:
                    a ^= b
                elif sub[j]>>i&1:
                    b ^= a
                c = xor[0]^a^b
                best = min(best,max(a,b,c)-min(a,b,c))
        return best
