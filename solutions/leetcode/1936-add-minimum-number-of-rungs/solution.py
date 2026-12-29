class Solution:
    def addRungs(self, rungs, dist):
        prev = total = 0
        for height in rungs:
            total += (height - prev - 1) // dist
            prev = height
        return total
