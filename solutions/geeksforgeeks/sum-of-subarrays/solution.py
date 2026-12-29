class Solution:
    def subarraySum(self, arr):
        n = len(arr)
        return sum(x*(i+1)*(n-i) for i,x in enumerate(arr))
