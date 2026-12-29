class Solution:
    def missingRanges(self, arr, lower, upper):
        out = []
        for x in arr:
            if lower<x: out.append([lower,x-1])
            lower = x+1
        if lower<=upper: out.append([lower,upper])
        return out
