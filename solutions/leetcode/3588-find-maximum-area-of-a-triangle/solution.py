class Solution:
    def maxArea(self, coords):
        best = 0
        for axis in (0,1):
            groups = {}
            for p in coords:
                a,b = p[axis],p[1-axis]
                l,h = groups.get(a,(b,b))
                groups[a] = min(l,b),max(h,b)
            lo,hi = min(groups),max(groups)
            for x,(l,h) in groups.items():
                best = max(best,(h-l)*max(x-lo,hi-x))
        return best or -1
