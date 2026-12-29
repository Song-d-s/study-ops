class Solution:
    def maxHeight(self, arr, m):
        lo, hi = 0, max(arr)
        while lo < hi:
            h = (lo + hi + 1) // 2
            if sum(x-h for x in arr if x>h) >= m:
                lo = h
            else:
                hi = h-1
        return lo
