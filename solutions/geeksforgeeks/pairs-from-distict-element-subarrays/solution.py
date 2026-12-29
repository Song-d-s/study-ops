class Solution:
    def countPairs(self, arr):
        last = {}
        left = ans = 0
        for i,x in enumerate(arr):
            left = max(left,last.get(x,-1)+1)
            ans += i-left
            last[x] = i
        return ans
