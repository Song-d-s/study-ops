class Solution:
    def rangeAddQueries(self, n, queries):
        diff = [[0]*(n+1) for _ in range(n+1)]
        for a,b,c,d in queries:
            diff[a][b] += 1
            diff[c+1][b] -= 1
            diff[a][d+1] -= 1
            diff[c+1][d+1] += 1
        for i in range(n):
            run = 0
            for j in range(n):
                run += diff[i][j]
                diff[i][j] = run+(diff[i-1][j] if i else 0)
        return [row[:n] for row in diff[:n]]
