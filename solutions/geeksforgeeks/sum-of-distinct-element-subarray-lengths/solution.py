class Solution:
    def sumOfLengths(self, arr):
        last = {}
        ans = left = 0
        for i,x in enumerate(arr):
            left = max(left,last.get(x,-1)+1)
            n = i-left+1
            ans += n*(n+1)//2
            last[x] = i
        return ans%1000000007
