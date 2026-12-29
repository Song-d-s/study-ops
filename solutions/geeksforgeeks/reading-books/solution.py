class Solution:
    def maxPoint(self, k, arr1, arr2):
        return max((k//t)*v for t,v in zip(arr1,arr2))
