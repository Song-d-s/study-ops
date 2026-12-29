class Solution:
    def shortestPath(self, k, mat):
        from collections import deque
        n,m = len(mat),len(mat[0])
        best = [[-1]*m for _ in mat]
        best[0][0] = k
        q = deque([(0,0,k,0)])
        while q:
            i,j,b,d = q.popleft()
            if i==n-1 and j==m-1: return d
            if d==i+j and b>=n+m-i-j-2: return n+m-2
            for x,y in ((i+1,j),(i,j+1),(i-1,j),(i,j-1)):
                if 0<=x<n and 0<=y<m:
                    r = b-mat[x][y]
                    if r>best[x][y]:
                        best[x][y] = r
                        q.append((x,y,r,d+1))
        return -1
