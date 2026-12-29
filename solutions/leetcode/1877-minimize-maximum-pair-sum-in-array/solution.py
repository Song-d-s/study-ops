class Solution:
    def minPairSum(self,nums):
        nums.sort()
        return max(a+b for a,b in zip(nums,reversed(nums)))
