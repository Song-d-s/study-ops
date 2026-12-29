class Solution:
    def canAliceWin(self, nums):
        small = sum(x for x in nums if x < 10)
        return 2 * small != sum(nums)
