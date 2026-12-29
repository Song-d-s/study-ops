class Solution:
    def firstCompleteIndex(self, arr, mat):
        m,n = len(mat),len(mat[0])
        rows = [n]*m
        cols = [m]*n
        pos = {x:(i,j) for i,row in enumerate(mat) for j,x in enumerate(row)}
        for k,x in enumerate(arr):
            i,j = pos[x]
            rows[i] -= 1
            cols[j] -= 1
            if not rows[i] or not cols[j]:
                return k
