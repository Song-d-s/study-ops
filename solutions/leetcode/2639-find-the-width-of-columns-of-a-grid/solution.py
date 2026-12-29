class Solution:
    def findColumnWidth(self, grid):
        return [max(len(str(x)) for x in col) for col in zip(*grid)]
