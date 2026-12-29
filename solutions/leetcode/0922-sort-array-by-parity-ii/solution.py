class Solution:
    def sortArrayByParityII(self, nums):
        nums[::2], nums[1::2] = [x for x in nums if x % 2 == 0], [x for x in nums if x % 2]
        return nums
