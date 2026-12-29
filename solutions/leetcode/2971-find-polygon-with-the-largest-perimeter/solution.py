class Solution:
    def largestPerimeter(self, nums):
        total = 0
        best = -1
        for x in sorted(nums):
            if total>x:
                best = total+x
            total += x
        return best
