class Solution:
    def maximumInvitations(self, favorite):
        n = len(favorite)
        deg = [0]*n
        depth = [1]*n
        for v in favorite:
            deg[v] += 1
        q = [i for i in range(n) if not deg[i]]
        for i in q:
            j = favorite[i]
            depth[j] = max(depth[j],depth[i]+1)
            deg[j] -= 1
            if not deg[j]:
                q.append(j)
        pairs = longest = 0
        for i in range(n):
            if deg[i]:
                j = i
                size = 0
                while deg[j]:
                    deg[j] = 0
                    size += 1
                    j = favorite[j]
                if size==2:
                    pairs += depth[i]+depth[favorite[i]]
                longest = max(longest,size)
        return max(pairs,longest)
