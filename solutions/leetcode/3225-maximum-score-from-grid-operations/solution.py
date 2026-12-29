class Solution:
    def maximumScore(self, grid):
        from itertools import accumulate
        n = len(grid)
        cols = zip(*grid)
        prev = list(accumulate(next(cols),initial=0))
        base = [0]*(n+1)
        full = [0]*(n+1)
        for col in cols:
            p = list(accumulate(col,initial=0))
            a,b = [],[]
            for c in range(n+1):
                best = covered = 0
                for j in range(n+1):
                    v = max(full[j],base[j]+prev[c]-prev[j])
                    best = max(best,v)
                    covered = max(covered,v+p[j]-p[c])
                a.append(best)
                b.append(max(covered,best))
            base,full,prev = a,b,p
        return max(full)
