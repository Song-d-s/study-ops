class Solution:
    def minMaxGame(self, nums):
        while len(nums) > 1:
            nums = [(min if i%2 == 0 else max)(nums[2*i:2*i+2]) for i in range(len(nums)//2)]
        return nums[0]
