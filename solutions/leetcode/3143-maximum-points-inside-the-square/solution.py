class Solution:
    def maxPointsInsideSquare(self, points, s):
        nearest = {}
        limit = float('inf')
        for (x,y),c in zip(points,s):
            d = max(abs(x),abs(y))
            prev = nearest.get(c,float('inf'))
            limit = min(limit,max(d,prev))
            nearest[c] = min(prev,d)
        return sum(d<limit for d in nearest.values())
