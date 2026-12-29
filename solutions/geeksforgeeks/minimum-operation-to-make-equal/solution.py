class Solution:
    def minOps(self, arr):
        return sum(arr)-len(arr)*min(arr)
