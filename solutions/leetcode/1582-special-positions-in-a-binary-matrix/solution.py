class Solution:
    def numSpecial(self, mat):
        cols = list(map(sum,zip(*mat)))
        return sum(sum(row) == 1 and cols[row.index(1)] == 1 for row in mat)
