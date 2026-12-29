class Solution:
    def minSteps(self, mat):
        from collections import deque
        n=len(mat)
        q=deque()
        for i,row in enumerate(mat):
            if not row[0]:
                row[0]=1
                q.append((i,0))
        steps=0
        while q:
            for _ in range(len(q)):
                i,j=q.popleft()
                if j==n-1: return steps
                for x,y in ((i,j+1),(i,j-1),(i-1,j),(i+1,j)):
                    if 0<=x<n and 0<=y<n and not mat[x][y]:
                        mat[x][y]=1
                        q.append((x,y))
            steps+=1
        return -1
