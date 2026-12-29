class Solution:
    def minimumEffortPath(self,heights):
        import heapq
        m,n=len(heights),len(heights[0])
        h=[(0,0,0)]
        d={(0,0):0}
        while h:
            v,i,j=heapq.heappop(h)
            if (i,j)==(m-1,n-1): return v
            if v>d[i,j]: continue
            for a,b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if 0<=a<m and 0<=b<n:
                    x=max(v,abs(heights[a][b]-heights[i][j]))
                    if x<d.get((a,b),float('inf')):
                        d[a,b]=x
                        heapq.heappush(h,(x,a,b))
