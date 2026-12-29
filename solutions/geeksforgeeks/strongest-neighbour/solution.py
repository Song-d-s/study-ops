class Solution:
    def maxAdj(self, arr):
        return [max(a,b) for a,b in zip(arr,arr[1:])]
