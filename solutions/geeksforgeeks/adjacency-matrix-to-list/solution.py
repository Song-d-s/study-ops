class Solution:
    def matToAdj(self, mat):
        return [[j for j,x in enumerate(row) if x] for row in mat]
