class Solution:
    def findCeil(self, arr, x):
        from bisect import bisect_left
        i=bisect_left(arr,x)
        return i if i<len(arr) else -1
