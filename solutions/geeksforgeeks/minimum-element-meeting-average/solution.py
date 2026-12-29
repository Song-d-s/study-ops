class Solution:
    def minimumInteger(self, arr):
        s,n = sum(arr),len(arr)
        return min(x for x in arr if x*n >= s)
