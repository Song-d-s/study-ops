class Solution:
    def minCost(self, arr, b, k):
        direct = sum(abs(x-y) for x,y in zip(arr,b))
        return min(direct,k+sum(abs(x-y) for x,y in zip(sorted(arr),sorted(b))))
