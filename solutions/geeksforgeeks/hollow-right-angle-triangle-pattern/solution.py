class Solution:
    def printPattern(self, n):
        for i in range(n):
            print(' '.join('*' if j in (0,i) or i == n-1 else ' ' for j in range(i+1)))
