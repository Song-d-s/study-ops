class Solution:
    def minCut(self, a, b):
        w,h=sorted((a,b))
        best=w*h
        seen={}
        def tile(row,used):
            nonlocal best
            if used>=best or seen.get(row,best)<=used: return
            seen[row]=used
            y=min(row)
            if y==h:
                best=used
                return
            i=row.index(y)
            size=1
            while size<h-y and i+size<w and row[i+size]==y: size+=1
            for k in range(size,0,-1):
                tile(row[:i]+(y+k,)*k+row[i+k:],used+1)
        tile((0,)*w,0)
        return best
