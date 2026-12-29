class Solution:
    def numberOfArrays(self, differences, lower, upper):
        lo = hi = offset = 0
        for d in differences:
            offset += d
            lo = min(lo,offset)
            hi = max(hi,offset)
        return max(0,upper-lower+1-(hi-lo))
