class Solution:
    def maxValue(self, arr):
        ans = 0
        for s in (-1,1):
            a = [x+s*i for i,x in enumerate(arr)]
            ans = max(ans,max(a)-min(a))
        return ans
