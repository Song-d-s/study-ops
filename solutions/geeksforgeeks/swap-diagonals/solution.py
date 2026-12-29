class Solution:
    def swapDiagonal(self, mat):
        for i,row in enumerate(mat):
            row[i],row[-1-i]=row[-1-i],row[i]
        return mat
