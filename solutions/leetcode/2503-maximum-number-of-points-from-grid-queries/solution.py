class Solution:
    def maxPoints(self, grid, queries):
        from heapq import heappush,heappop
        m,n = len(grid),len(grid[0])
        heap = [(grid[0][0],0,0)]
        seen = {(0,0)}
        ans = [0]*len(queries)
        count = 0
        for k in sorted(range(len(queries)),key=queries.__getitem__):
            while heap and heap[0][0]<queries[k]:
                _,i,j = heappop(heap)
                count += 1
                for x,y in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                    if 0<=x<m and 0<=y<n and (x,y) not in seen:
                        seen.add((x,y))
                        heappush(heap,(grid[x][y],x,y))
            ans[k] = count
        return ans
