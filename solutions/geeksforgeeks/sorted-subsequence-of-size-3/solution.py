class Solution:
    def find3Numbers(self, arr):
        lo = mid = float("inf")
        for x in arr:
            if x<=lo: lo=x
            elif x<=mid: start,mid=lo,x
            else: return [start,mid,x]
        return []
