class Solution:
    def minSum(self, arr):
        if len(arr)<4:
            return min(arr)
        a = b = c = d = 0
        for x in arr:
            a,b,c,d = b,c,d,x+min(a,b,c,d)
        return min(a,b,c,d)
