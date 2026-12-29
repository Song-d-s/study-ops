class Solution:
    def checkValid(self, matrix):
        n = len(matrix)
        expected = set(range(1,n+1))
        return all(set(row) == expected for row in matrix) and all(set(col) == expected for col in zip(*matrix))
