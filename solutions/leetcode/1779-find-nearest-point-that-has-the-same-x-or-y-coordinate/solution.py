class Solution:
    def nearestValidPoint(self, x, y, points):
        points = ((abs(x-u)+abs(y-v), i) for i,(u,v) in enumerate(points) if u==x or v==y)
        return min(points, default=(0,-1))[1]
