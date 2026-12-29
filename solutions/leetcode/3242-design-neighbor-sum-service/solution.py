class NeighborSum:
    def __init__(self, grid):
        self.grid = grid
        self.pos = {v:(i,j) for i,row in enumerate(grid) for j,v in enumerate(row)}

    def total(self, value, offsets):
        i,j = self.pos[value]
        n = len(self.grid)
        return sum(self.grid[i+a][j+b] for a,b in offsets if 0 <= i+a < n and 0 <= j+b < n)

    def adjacentSum(self, value):
        return self.total(value, ((0,1),(1,0),(-1,0),(0,-1)))

    def diagonalSum(self, value):
        return self.total(value, ((1,1),(1,-1),(-1,1),(-1,-1)))
