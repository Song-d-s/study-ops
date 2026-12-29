class Solution:
    def isIntersect(self, intervals):
        intervals.sort()
        return any(a[1]>=b[0] for a,b in zip(intervals,intervals[1:]))
