class Solution:
    def maximumTripletValue(self, nums):
        best = diff = high = 0
        for x in nums:
            best = max(best, diff*x)
            diff = max(diff, high-x)
            high = max(high,x)
        return best
