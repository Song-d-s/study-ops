class Solution:
    def rearrangeArray(self, nums):
        nums.sort()
        mid = (len(nums)+1)//2
        ans = nums[:]
        ans[::2] = nums[:mid]
        ans[1::2] = nums[mid:]
        return ans
