class Solution:
    def loudAndRich(self,richer,quiet):
        from functools import cache
        adj=[[] for _ in quiet]
        for a,b in richer: adj[b].append(a)
        @cache
        def best(i):
            return min([i]+[best(j) for j in adj[i]],key=quiet.__getitem__)
        return [best(i) for i in range(len(quiet))]
