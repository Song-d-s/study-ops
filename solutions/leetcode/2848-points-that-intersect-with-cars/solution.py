class Solution:
    def numberOfPoints(self, nums):
        points = set()
        for a,b in nums:
            points.update(range(a,b+1))
        return len(points)
