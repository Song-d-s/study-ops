class Solution:
    def maximumValueSum(self, nums, k, edges):
        a,b = 0,-float('inf')
        for x in nums:
            y = x^k
            a,b = max(a+x,b+y),max(b+x,a+y)
        return a
