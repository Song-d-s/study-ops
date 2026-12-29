class Solution:
    def maxSum(self, grid):
        best = 0
        for top,mid,bottom in zip(grid,grid[1:],grid[2:]):
            for i in range(len(mid)-2):
                best = max(best,sum(top[i:i+3])+mid[i+1]+sum(bottom[i:i+3]))
        return best
