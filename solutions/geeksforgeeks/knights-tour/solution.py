class Solution:
    def knightTour(self, n):
        if 1<n<5: return []
        board=[[-1]*n for _ in range(n)]
        moves=[(a,b) for a in (-2,-1,1,2) for b in (-2,-1,1,2) if abs(a)+abs(b)==3]
        def choices(i,j):
            return [(i+a,j+b) for a,b in moves if 0<=i+a<n and 0<=j+b<n and board[i+a][j+b]<0]
        def visit(i,j,k):
            board[i][j]=k
            if k==n*n-1: return True
            for x,y in sorted(choices(i,j),key=lambda z:len(choices(*z))):
                if visit(x,y,k+1): return True
            board[i][j]=-1
            return False
        return board if visit(0,0,0) else []
