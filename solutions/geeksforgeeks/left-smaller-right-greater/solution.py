class Solution:
    def findElement(self, arr):
        from itertools import accumulate
        s = list(accumulate(reversed(arr),min))[::-1]
        m = arr[0]
        for i in range(1,len(arr)-1):
            if m<=arr[i]<=s[i+1]: return arr[i]
            m = max(m,arr[i])
        return -1
