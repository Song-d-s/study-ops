class Solution:
    def allCellsDistOrder(self, rows, cols, rCenter, cCenter):
        cells = [[i, j] for i in range(rows) for j in range(cols)]
        return sorted(cells, key=lambda p: abs(p[0]-rCenter) + abs(p[1]-cCenter))
