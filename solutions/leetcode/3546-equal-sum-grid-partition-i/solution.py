class Solution:
    def canPartitionGrid(self, grid):
        total = sum(map(sum,grid))
        for lines in (grid,zip(*grid)):
            prefix = 0
            for row in lines:
                prefix += sum(row)
                if prefix*2==total:
                    return True
        return False
