class Solution:
    def magicSquare(self, mat):
        n = len(mat)
        goal = n*(n*n+1)//2
        if any(sum(row)!=goal for row in mat):
            return False
        if any(sum(col)!=goal for col in zip(*mat)):
            return False
        if sum(mat[i][i] for i in range(n)) != goal:
            return False
        if sum(mat[i][~i] for i in range(n)) != goal:
            return False
        seen = bytearray(n*n+1)
        for row in mat:
            for x in row:
                if not 1<=x<=n*n or seen[x]:
                    return False
                seen[x] = 1
        return True
