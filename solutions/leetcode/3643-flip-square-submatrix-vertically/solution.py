class Solution:
    def reverseSubmatrix(self, grid, x, y, k):
        for i in range(k//2):
            a = grid[x+i]
            b = grid[x+k-1-i]
            a[y:y+k],b[y:y+k] = b[y:y+k],a[y:y+k]
        return grid
