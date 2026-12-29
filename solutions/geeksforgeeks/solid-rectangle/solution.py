class Solution:
    def printSolidRectangle(self, n, m):
        for i in range(n):
            print(' '.join(['*']*m))
