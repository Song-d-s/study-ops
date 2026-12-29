class Solution:
    def deleteGreatestValue(self, grid):
        return sum(max(col) for col in zip(*map(sorted,grid)))
