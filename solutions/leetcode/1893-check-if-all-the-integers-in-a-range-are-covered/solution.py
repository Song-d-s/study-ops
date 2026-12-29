class Solution:
    def isCovered(self, ranges, left, right):
        for a,b in sorted(ranges):
            if a > left:
                break
            left = max(left,b+1)
        return left > right
