class Solution:
    def minAbsDiff(self, grid, k):
        m,n = len(grid),len(grid[0])
        ans = []
        for i in range(m-k+1):
            row = []
            for j in range(n-k+1):
                vals = sorted({v for line in grid[i:i+k] for v in line[j:j+k]})
                row.append(min((b-a for a,b in zip(vals,vals[1:])),default=0))
            ans.append(row)
        return ans
