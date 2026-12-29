class Solution:
    def maxSubMatSum(self, mat, queries):
        n,m = len(mat),len(mat[0])
        p = [[0]*(m+1)]
        for row in mat:
            s = 0
            line = [0]
            for j,x in enumerate(row,1):
                s += x
                line.append(p[-1][j]+s)
            p.append(line)
        cache = {}
        for a,b in queries:
            if (a,b) in cache: continue
            best = 0
            for i in range(a,n+1):
                hi,lo = p[i],p[i-a]
                for j in range(b,m+1):
                    v = hi[j]-lo[j]-hi[j-b]+lo[j-b]
                    if v>best: best=v
            cache[a,b] = best
        return [cache[a,b] for a,b in queries]
