class Solution:
    def minMoves(self, arr):
        last = -1
        ans = 0
        for i,x in enumerate(arr):
            if x:
                ans = max(ans,i if last<0 else (i-last)//2)
                last = i
        return -1 if last<0 else max(ans,len(arr)-1-last)
