class Solution:
    def ropeCutting(self, arr):
        arr.sort()
        return [len(arr)-i for i in range(1,len(arr)) if arr[i]!=arr[i-1]]
