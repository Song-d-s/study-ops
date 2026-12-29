class Solution:
    def minRectanglesToCoverPoints(self, points, w):
        end = -1
        count = 0
        for x,y in sorted(points):
            if x>end:
                end = x+w
                count += 1
        return count
