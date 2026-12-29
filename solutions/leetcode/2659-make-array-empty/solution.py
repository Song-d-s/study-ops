class Solution:
    def countOperationsToEmptyArray(self, nums):
        n = len(nums)
        order = sorted(range(n),key=nums.__getitem__)
        ans = n
        for i in range(1,n):
            if order[i]<order[i-1]:
                ans += n-i
        return ans
