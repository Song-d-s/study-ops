class Solution:
    def numberOfCells(self, r, c, u, d, mat):
        from collections import deque
        if mat[r][c] == '#': return 0
        n, m = len(mat), len(mat[0])
        seen = [bytearray(m) for _ in range(n)]
        q = deque([(r,c,0)])
        ans = 0
        while q:
            i,j,k = q.popleft()
            if seen[i][j]: continue
            seen[i][j] = 1
            ans += 1
            for x,y in ((i,j-1),(i,j+1),(i+1,j),(i-1,j)):
                if 0<=x<n and 0<=y<m and not seen[x][y] and mat[x][y]!='#':
                    z = k + (x<i)
                    if z<=u and z+x-r<=d:
                        if x<i: q.append((x,y,z))
                        else: q.appendleft((x,y,z))
        return ans
